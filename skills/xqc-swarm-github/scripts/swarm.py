"""Collect public GitHub repository metadata. Requires Python 3.10+ and gh."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import time


def request(query, page):
    cmd = ["gh", "api", "--hostname", "github.com", "-X", "GET", "search/repositories",
           "-f", f"q={query} is:public fork:false", "-f", "per_page=100", "-f", f"page={page}"]
    for attempt in range(3):
        try:
            p = subprocess.run(cmd, capture_output=True, timeout=55)
            if not p.returncode:
                data = json.loads(p.stdout)
                if not data["incomplete_results"]:
                    return data
                error = "incomplete_results"
            else:
                error = p.stderr.decode(errors="replace")[:220]
                if "HTTP 422" in error or "HTTP 401" in error:
                    break
        except (subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
            error = type(exc).__name__
        if attempt < 2:
            time.sleep(65 if re.search("403|429|rate limit", error, re.I) else 5)
    raise RuntimeError(error)


def collect(db, plan):
    pending = []
    for branch in plan:
        query, reason, pattern = (branch[k].strip() for k in ("q", "bridge", "match"))
        if not query or not reason or not pattern or re.search(r"\b(is|fork|user|org|repo):", query, re.I):
            raise ValueError(query)
        rx = re.compile(pattern, re.I)
        if rx.search("") or not 1 <= branch["pages"] <= 10:
            raise ValueError(branch)
        key = hashlib.sha256(json.dumps([query, reason, pattern]).encode()).hexdigest()
        pending.append((key, query, reason, rx, branch["pages"]))
    last = 0
    for page in range(1, 11):
        for key, q, bridge, rx, limit in pending:
            if page > limit or db.execute("select 1 from pages where k=? and (n=? or (n<? and done))",
                                          (key, page, page)).fetchone():
                continue
            time.sleep(max(0, 2.2 - (time.monotonic() - last)))
            last = time.monotonic()
            result = request(q, page)
            items = result["items"]
            with db:
                for r in items:
                    if r["private"] or r["fork"]:
                        continue
                    desc = r.get("description") or ""
                    topics = " ".join(r.get("topics", []))
                    hit = rx.search(" ".join([r["name"], desc, topics]))
                    db.execute("insert or replace into repos values(?,?,?,?,?,?,?,?)",
                               (r["id"], r["full_name"], desc, topics, r["stargazers_count"],
                                r["pushed_at"], (r.get("license") or {}).get("spdx_id"), r["archived"]))
                    db.execute("insert or replace into hits values(?,?,?,?,?)",
                               (r["id"], key, q, bridge, hit.group() if hit else None))
                db.execute("insert into pages values(?,?,?,?,?,datetime('now'))",
                           (key, page, len(items), len(items) < 100 or page*100 >= result["total_count"], q))
            print(q, page, len(items), flush=True)


def export(db, folder):
    count = 0
    excluded = folder / "exclude.txt"
    skip = set(excluded.read_text("utf-8-sig").split()) if excluded.exists() else set()
    with (folder / "catalog.jsonl").open("w", encoding="utf8") as out:
        for row in db.execute("select * from repos order by id"):
            reasons = [dict(x) for x in db.execute(
                "select q,bridge,evidence from hits where id=? and evidence is not null", (row["id"],))]
            accepted = bool(reasons) and str(row["id"]) not in skip
            count += accepted
            out.write(json.dumps(dict(row, links=reasons, accepted=accepted), ensure_ascii=False) + "\n")
    print("raw, unique, screened:", db.execute("select coalesce(sum(raw),0) from pages").fetchone()[0],
          db.execute("select count(*) from repos").fetchone()[0], count)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--plan", type=Path)
    args = parser.parse_args()
    args.folder.mkdir(exist_ok=True, parents=True)
    db = sqlite3.connect(args.folder / "swarm.db")
    db.row_factory = sqlite3.Row
    db.executescript("""
    create table if not exists pages(k,n,raw,done,q,utc,primary key(k,n));
    create table if not exists repos(id integer primary key,name,description,topics,stars,pushed,license,archived);
    create table if not exists hits(id,k,q,bridge,evidence,primary key(id,k));
    """)
    try:
        if args.plan:
            collect(db, json.loads(args.plan.read_text("utf-8-sig")))
    finally:
        export(db, args.folder)
        db.close()

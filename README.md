<p align="center"><a href="https://github.com/Vper496/xqc-overdrive/releases/download/v1.1.0/XQC-Overdrive-EN.mp4"><img src="assets/intro.gif" width="800" alt="XQC Overdrive · Search wider. Test what works."></a></p>

# XQC Overdrive

[中文](README.zh-CN.md) · [24-second demo](https://github.com/Vper496/xqc-overdrive/releases/download/v1.1.0/XQC-Overdrive-EN.mp4) · [Get both skills](https://github.com/Vper496/xqc-overdrive/releases/download/v1.1.0/xqc-overdrive-skills.zip)

**When does a robot foot touch the ground? Ask an audio engineer.** A footstrike and a drum hit both have an onset. Searching for that mechanism leads to code you might miss by searching for robots alone.

* [**XQC Swarm GitHub**](skills/xqc-swarm-github/SKILL.md) turns a project bottleneck into cross-disciplinary searches. It tracks unique repository IDs, screens metadata and asks Codex to verify promising implementations at pinned commits. Full runs target 10,000 relevant unique public repositories and can consume substantial time and API quota. Set a smaller budget to start.
* [**XQC Everything**](skills/xqc-everything/SKILL.md) infers what quality means for the current task, chooses specialist techniques and checks the result against the original goal. It works independently of Swarm.

Ask Codex to install both skills, then restart it. Both skills ship with English instructions and prompts.

```text
Use $skill-installer to install skills/xqc-everything and skills/xqc-swarm-github from Vper496/xqc-overdrive at v1.1.0.
```

Try this in a project:

```text
$xqc-swarm-github Take one recurring failure. Search one page each in two unrelated fields. Show a pinned source and where the analogy breaks.
$xqc-everything Test the idea against the current baseline in isolation. Keep the original intact. Show the trade-off.
```

## Reproduce the example

Python 3.10+. Search requires an authenticated GitHub CLI. Review search plans and regular expressions before running them. Keep private information out of queries.

```sh
python skills/xqc-swarm-github/scripts/swarm.py runs/onset --plan demo/plan.json
python demo/contact.py
```

Two one-page searches yielded [85 hits and 74 unique IDs](demo/hits.tsv). Search ranking changes. Reuse the run directory to resume or use a fresh one to refresh.

A [music onset detector](https://github.com/jesse-scam/algorithmic-beat-mapping-unity/blob/3c50c75e4d39bd6d1e68be7fedf22cf7a9ef8d3e/Assets/Lib/Internal/SpectralFluxAnalyzer.cs#L56-L112) inspired a causal rolling threshold. The offline example uses ten synthetic traces with a deliberate step in the noise floor. The fixed threshold caught 40 of 80 pulses with zero false alarms. The rolling threshold caught all 80 but also fired on ten baseline changes. No hardware measurements or general performance claims.

Independent community project. No affiliation with or endorsement by xQc, OpenAI or GitHub. MIT licensed.

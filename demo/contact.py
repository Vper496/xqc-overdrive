"""Illustrative causal onset detector on two controlled synthetic noise floors."""
from statistics import median
from random import Random

EVENTS = [80, 180, 300, 450, 590, 715, 810, 955]


def trace(seed):
    rng = Random(seed)
    for i in range(1000):
        floor = 0.05 if i < 500 else 0.50
        yield floor + rng.uniform(-0.04, 0.04) + (0.32 if i in EVENTS else 0)


def detect(samples, adaptive):
    hits = []
    for i in range(32, len(samples)):
        threshold = median(samples[i-32:i]) + 0.20 if adaptive else 0.65
        if samples[i] > threshold and (not hits or i - hits[-1] >= 20):
            hits.append(i)
    return hits


if __name__ == "__main__":
    for mode in (False, True):
        matched = false = 0
        for seed in range(10):
            hits = set(detect(list(trace(seed)), mode))
            matched += len(hits.intersection(EVENTS))
            false += len(hits.difference(EVENTS))
        print("rolling" if mode else "fixed", f"exact hits {matched}/80 | false alarms {false}")

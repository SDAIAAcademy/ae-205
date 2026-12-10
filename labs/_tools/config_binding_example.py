"""Numbers of the slide `setting-not-applied` (Day 2, session 2): the fraud-review service, whose hold
threshold was raised in its environment file but which still holds claims at the old threshold.

Seeded and standard library only:  python labs/_tools/config_binding_example.py

It draws one hour of review scores, counts the share of claims held (score at or above the threshold)
at the old and at the new threshold, and prints the share the dashboard showed in the hour after the
change, which is the old one because the running process never read the new value.
"""

from __future__ import annotations

import random

SEED = 2052
CLAIMS_IN_HOUR = 1840
OLD, NEW = 0.65, 0.80


def held_share(scores: list[float], threshold: float) -> float:
    return 100 * sum(s >= threshold for s in scores) / len(scores)


def main() -> None:
    rng = random.Random(SEED)
    scores = [rng.betavariate(3, 3) for _ in range(CLAIMS_IN_HOUR)]
    old, new = held_share(scores, OLD), held_share(scores, NEW)
    print(f"claims in the hour after the change: {CLAIMS_IN_HOUR}")
    print(f"held at {OLD:.2f} (what the process still uses): {old:.1f}%  ({round(old * CLAIMS_IN_HOUR / 100)} claims)")
    print(f"held at {NEW:.2f} (what the file now says):     {new:.1f}%  ({round(new * CLAIMS_IN_HOUR / 100)} claims)")


if __name__ == "__main__":
    main()

# AI Security Log Checker

## What it does

Reads auth logs and flags IPs that look like brute-force attacks. It starts with simple failure counts, then adds time windows, sliding windows, and finally an Isolation Forest model that ranks the most unusual login patterns.

## How to run it

From the `ai-security` folder:

```
python make_log2.py
python ai_log_detector3.py
```

`make_log2.py` builds a fake log (`big_auth2.log`). The detector scripts score each IP and print alerts. Earlier checkers (`checker.py` through `checker6.py`) work the same way against `auth.log`, `test_log.txt`, or `big_auth.log`.

## What I learned

Rules alone miss some attacks, and pure AI can flag odd-but-harmless users. Combining counts, time, and model scores works better than any one approach. Lower Isolation Forest scores mean stranger behavior, which is useful for ranking instead of only yes/no labels.

## Weaknesses I found

- **Window boundary problem:** Fixed minute buckets can split a burst across two windows, so each side stays under the threshold and the attack is missed.
- **Slow attacker:** Spreading failures over minutes (one per minute) can dodge short sliding windows while still looking suspicious in overall fail ratio.
- **Contamination problem:** Isolation Forest expects a fixed share of outliers. If that setting is wrong, real attackers can look "normal," or busy legitimate users can get ranked as strange.

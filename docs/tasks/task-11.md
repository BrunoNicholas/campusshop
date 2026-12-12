# Task 11: Exploratory testing and emerging systems (6 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 13  
**Deliverable:** `docs/exploratory-session.md, docs/ml-testing-note.md`

## Requirement made

One chartered session-based exploratory test with timestamps and time split (design / execution / investigation). Short answer (≤300 words) on how testing would change for an ML recommended-items feature.

## Requirement being tested

UI and API behaviours the scripted suite did not name: coupon case, duplicate lines, extra JSON fields, blank sku, whitespace header, catalogue item at stock 0.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| Charter session | manual notes 11 Dec | ~15 design / 25 execution / 20 investigation |
| Lowercase welcome5 | exploratory | 400 (matches code) |
| Duplicate MUG lines | exploratory | priced separately · total 24.50 |
| Extra JSON field | exploratory | ignored |
| Blank sku | exploratory | 400, weak message |
| Whitespace header | exploratory | stripped → 401 |
| CAP at stock 0 | exploratory | feeds DEF-07 |

## Steps to reproduce

Exploratory is manual. Replay the charter probes:

```bash
cd campusshop
source .venv313/bin/activate
PYTHONPATH=src python -m campusshop
```

Against http://127.0.0.1:5000 (API or /ui):

1. Create with coupon `welcome5` (lowercase) → expect 400.
2. Create two separate MUG lines qty 1 each → expect total 24.50 (priced separately).
3. POST an extra unknown JSON field → order still created.
4. Blank sku → 400 with a weak message.
5. Header `X-Customer-Id` set to spaces only → 401.
6. Order one CAP (stock 0) qty 1 and pay → succeeds (DEF-07).

Session notes: `docs/exploratory-session.md` (about 15 / 25 / 20 minutes).
ML short answer: `docs/ml-testing-note.md` (at most 300 words).

## Notes

- No thirteenth defect found.
- Honest about time: not one clean stopwatch 60-minute block.
- ML note: start from training data and joins, evaluate with held-out ranking sliced by customer type, assert properties (real SKUs, no negative price), pin model version, watch click-rate drift after release. Pricing does not drift unless code changes; recommendations will.

## Outcome

Session notes and ML note written. No new defect beyond DEF-01…12.

Next: [task-12.md](task-12.md)

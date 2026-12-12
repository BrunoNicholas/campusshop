# Task 9: Performance and load testing (8 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 11  
**Deliverable:** `perf/locustfile.py, reports/perf/, docs/performance.md`

## Requirement made

Workload model. Load test at expected load and stress test until degradation. Capture p50, p95, p99, throughput, error rate. Name bottleneck and the soak you would add.

## Requirement being tested

`POST /orders` and `GET /orders/{id}` on localhost only, mix about 80% reads / 20% writes, think time 1–2 s.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| Load 10 users / 20 s | Locust | 132 req · 0 fail · ~6.7 rps · p50 6 / p95 10 / p99 12 ms |
| Stress 80 users / 25 s | Locust | 1349 req · 0 fail · ~54 rps · p50 6 / p95 37 / p99 47 ms |
| Soak | not run | Would watch RSS, FDs, open SQLite, flat-load p95 |

## Steps to reproduce

Terminal 1 — local server only:

```bash
cd campusshop
source .venv313/bin/activate
PYTHONPATH=src python -m campusshop
# http://127.0.0.1:5000
```

Terminal 2 — Locust:

```bash
cd campusshop
source .venv313/bin/activate

# Load: 10 users, 20 s
locust -f perf/locustfile.py --host=http://127.0.0.1:5000 \
  --users 10 --spawn-rate 2 --run-time 20s --headless \
  --csv=reports/perf/load --html=reports/perf/load.html

# Stress: 80 users, 25 s
locust -f perf/locustfile.py --host=http://127.0.0.1:5000 \
  --users 80 --spawn-rate 20 --run-time 25s --headless \
  --csv=reports/perf/stress --html=reports/perf/stress.html
```

Expected (recorded): load p95 about 10 ms, 0 failures; stress p95 about 37 ms, 0 failures. Write-up: `docs/performance.md`. Do not point Locust at any other host.

## Notes

- Saturation shows in the tail (p95 10 → 37 ms), not in errors.
- Likely bottleneck: `get_price` sleeps 0.001 s and `_resolve_lines` is O(n²), on a single Flask process.
- Localhost only. No other hosts scanned.

## Outcome

Load and stress captured. Soak planned, not claimed as run.

Next: [task-10.md](task-10.md)

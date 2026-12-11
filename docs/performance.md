# Performance

Host was `http://127.0.0.1:5000` only. Tool: Locust 2.48.0, script `perf/locustfile.py`. Tables are the Locust summary. CSV and HTML copies are in `reports/perf/`.

## Workload

I assumed a small campus shop in a break between lectures: students checking an order they just made, and a few people creating a new one. Mix is about 80% `GET /orders/{id}` and 20% `POST /orders`. Each user waits 1 to 2 seconds between requests (think time). On start, each user creates one order so the read has an id.

Load profile: ramp 2 users per second up to 10, hold for the rest of a 20 second run.
Stress profile: ramp 20 users per second up to 80, hold for the rest of a 25 second run.

## Results

Load, 10 users, 132 requests, 0 failures, about 6.7 requests/s.

| Request | p50 | p95 | p99 |
| --- | --- | --- | --- |
| GET /orders/{id} | 6 ms | 7 ms | 10 ms |
| POST /orders | 7 ms | 7 ms | 7 ms |
| All | 6 ms | 10 ms | 12 ms |

Stress, 80 users, 1349 requests, 0 failures, about 54 requests/s.

| Request | p50 | p95 | p99 |
| --- | --- | --- | --- |
| GET /orders/{id} | 6 ms | 26 ms | 38 ms |
| POST /orders | 7 ms | 13 ms | 40 ms |
| Setup creates (80 at once) | 40 ms | 51 ms | 55 ms |
| All | 6 ms | 37 ms | 47 ms |

## What I think is going on

The service did not fall over at 80 users. Error rate stayed 0. The median barely moved. The tail did: p95 went from 10 ms to 37 ms, and the burst of 80 creates at the start sat around 40 to 55 ms. I am calling that the start of saturation, not a hard stop. I would need a longer ramp, past this laptop's Flask dev server, before I could name a user count where errors begin.

The likely bottleneck is `InMemoryInventory.get_price`, which sleeps 1 ms on every call, and `_resolve_lines`, which asks for every price once per line. One line is cheap. A 20-line order does that work 400 times. The dev server is also one process, so the 80 setup creates queue behind each other. That matches the setup row being the slow one.

For a memory leak I would add a soak: the same 10-user mix, left for at least an hour. I would watch the RSS of the Python process, the number of open file descriptors, and whether p95 climbs while the load stays flat. I am not claiming I ran that hour. The test run already warned that SQLite connections are left open when a service object is discarded, which is the first thing I would watch in a soak.

# Week 13 — 02-11-2026 to 08-11-2026

Kartik Bhargava · Backend & Integration (Form 2: Sprint 3 & Sprint 6)

**Sprint 3 · Task 4** (26-10-2026 → 20-11-2026): Exposed the unified /analyze REST endpoint, wrote integration tests and wired the backend to the frontend.

| Day | Date | Work | Commit message |
|---|---|---|---|
| 85 | Mon 02-11-2026 | Endpoint tests — dependency injection | `test(api): /analyze is served by whatever orchestrator is injected` |
| 86 | Tue 03-11-2026 | Keep the event loop free | `perf(orchestrator): run classification in a worker thread` |
| 87 | Wed 04-11-2026 | Concurrency regression test | `test(orchestrator): a blocking classifier must not serialize requests` |
| 88 | Thu 05-11-2026 | ML features — suspicious characters | `feat(ml): start backend port of the ML feature extractor` |
| 89 | Fri 06-11-2026 | ML features — compound TLDs | `feat(ml): add compound-TLD list` |
| 90 | Sat 07-11-2026 | ML features — entropy | `feat(ml): add character-entropy helper` |
| 91 | Sun 08-11-2026 | ML features — IPv4 hosts | `feat(ml): add IPv4 host detection` |

The timeline archive contains daily backend snapshots. This folder records the worklogs and available patches.

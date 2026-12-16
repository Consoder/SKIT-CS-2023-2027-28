# Week 17 — 30-11-2026 to 06-12-2026

Kartik Bhargava · Backend & Integration (Form 2: Sprint 3 & Sprint 6)

**Sprint 6 · Task 1** (21-11-2026 → 15-12-2026): Integrated VirusTotal and AbuseIPDB APIs with response normalization, retries and rate-limit handling.

| Day | Date | Work | Commit message |
|---|---|---|---|
| 113 | Mon 30-11-2026 | Threat-intel tests — normalization | `test(threat-intel): successful responses are normalized` |
| 114 | Tue 01-12-2026 | Threat-intel tests — 429 retry | `test(threat-intel): rate limit then success is retried` |
| 115 | Wed 02-12-2026 | Threat-intel tests — resolved IP | `test(threat-intel): AbuseIPDB receives the resolved IP, not the domain` |
| 116 | Thu 03-12-2026 | Threat-intel tests — unresolvable host | `test(threat-intel): AbuseIPDB skipped when the host can't be resolved` |
| 117 | Fri 04-12-2026 | Per-provider timeout | `fix(threat-intel): time out each provider independently` |
| 118 | Sat 05-12-2026 | Real threat intel in the pipeline | `feat(orchestrator): use VirusTotal/AbuseIPDB by default with a threat-intel timeout` |
| 119 | Sun 06-12-2026 | Threat-intel tests — provider outage | `test(threat-intel): persistent 5xx degrades gracefully` |

The timeline archive contains daily backend snapshots. This folder records the worklogs and available patches.

# Week 16 — 23-11-2026 to 29-11-2026

Kartik Bhargava · Backend & Integration (Form 2: Sprint 3 & Sprint 6)

**Sprint 6 · Task 1** (21-11-2026 → 15-12-2026): Integrated VirusTotal and AbuseIPDB APIs with response normalization, retries and rate-limit handling.

| Day | Date | Work | Commit message |
|---|---|---|---|
| 106 | Mon 23-11-2026 | Threat intel — retry helper | `feat(threat-intel): add request helper with retries on network and 5xx errors` |
| 107 | Tue 24-11-2026 | Threat intel — rate-limit handling | `feat(threat-intel): back off on HTTP 429 using Retry-After` |
| 108 | Wed 25-11-2026 | Threat intel — client + normalization | `feat(threat-intel): add VirusTotalAbuseIPDBClient with normalized output` |
| 109 | Thu 26-11-2026 | VirusTotal lookup | `feat(threat-intel): add VirusTotal URL report lookup` |
| 110 | Fri 27-11-2026 | AbuseIPDB lookup | `feat(threat-intel): add AbuseIPDB IP reputation lookup` |
| 111 | Sat 28-11-2026 | Concurrent provider checks | `feat(threat-intel): query both providers concurrently` |
| 112 | Sun 29-11-2026 | Threat-intel tests — no keys | `test(threat-intel): no API keys means no network calls` |

The timeline archive contains daily backend snapshots. This folder records the worklogs and available patches.

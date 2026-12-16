# Week 18 — 07-12-2026 to 13-12-2026

Kartik Bhargava · Backend & Integration (Form 2: Sprint 3 & Sprint 6)

**Sprint 6 · Task 1** (21-11-2026 → 15-12-2026): Integrated VirusTotal and AbuseIPDB APIs with response normalization, retries and rate-limit handling.

| Day | Date | Work | Commit message |
|---|---|---|---|
| 120 | Mon 07-12-2026 | Security battery — attack cases | `test(security): add adversarial input battery for /analyze` |
| 121 | Tue 08-12-2026 | Security battery — runner | `test(security): run and report every attack case against the live API` |
| 122 | Wed 09-12-2026 | Fix: oversized URL crashed the VirusTotal call | `fix(threat-intel): treat httpx.InvalidURL as non-retryable` |
| 123 | Thu 10-12-2026 | Fix: cap URL length at the boundary | `fix(schemas): reject URLs longer than 2048 characters` |
| 124 | Fri 11-12-2026 | Fix: DEBUG must default to False | `fix(config): default DEBUG to False so tracebacks never leak` |
| 125 | Sat 12-12-2026 | Rate limiting on /analyze | `feat(api): add per-client rate limiting with structured 429s` |
| 126 | Sun 13-12-2026 | Apply the limit to /analyze | `feat(api): enforce ANALYZE_RATE_LIMIT on /analyze` |

The timeline archive contains daily backend snapshots. This folder records the worklogs and available patches.

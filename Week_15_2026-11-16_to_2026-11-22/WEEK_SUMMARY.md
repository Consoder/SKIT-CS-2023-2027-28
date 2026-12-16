# Week 15 — 16-11-2026 to 22-11-2026

Kartik Bhargava · Backend & Integration (Form 2: Sprint 3 & Sprint 6)

**Sprint 3 · Task 4** (26-10-2026 → 20-11-2026): Exposed the unified /analyze REST endpoint, wrote integration tests and wired the backend to the frontend.

**Sprint 6 · Task 1** (21-11-2026 → 15-12-2026): Integrated VirusTotal and AbuseIPDB APIs with response normalization, retries and rate-limit handling.

| Day | Date | Work | Commit message |
|---|---|---|---|
| 99 | Mon 16-11-2026 | ML feature extractor class | `feat(ml): add MLFeatureExtractor implementing the FeatureExtractor protocol` |
| 100 | Tue 17-11-2026 | ML feature extractor — safe defaults | `fix(ml): fall back to full empty-feature defaults instead of {}` |
| 101 | Wed 18-11-2026 | Composite threat-intel client | `feat(orchestrator): run threat intel and DNS enrichment concurrently` |
| 102 | Thu 19-11-2026 | README — /analyze in structure | `docs: document /analyze endpoint and new services in README` |
| 103 | Fri 20-11-2026 | Sprint 3 · Task 4 wrap-up | `docs: mark Sprint 3.4 (/analyze endpoint + integration tests) complete` |
| 104 | Sat 21-11-2026 | Threat-intel API keys | `feat(config): add optional VirusTotal and AbuseIPDB API keys` |
| 105 | Sun 22-11-2026 | Threat intel — host → IP resolution | `feat(threat-intel): resolve hostnames to IPs for AbuseIPDB` |

The timeline archive contains daily backend snapshots. This folder records the worklogs and available patches.

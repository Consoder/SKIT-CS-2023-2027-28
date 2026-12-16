# Day 107 of 213 — Tuesday, 24 November 2026

**Week 16 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Threat intel — rate-limit handling

- 429 responses now wait for Retry-After (or the backoff) and retry instead of hammering the API.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/app/services/threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "feat(threat-intel): back off on HTTP 429 using Retry-After"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **42** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

# Day 125 of 213 — Saturday, 12 December 2026

**Week 18 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Rate limiting on /analyze

- We exhausted VirusTotal's real free-tier quota on ourselves while testing — so /analyze gets a limit (ANALYZE_RATE_LIMIT, default 20/minute) via slowapi.
- app/core/rate_limit.py: limiter + handler returning our own error format (rate_limit_exceeded). Registered in the app factory.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/app/core/config.py` |
| added | `backend/app/core/rate_limit.py` |
| modified | `backend/app/main.py` |
| modified | `backend/requirements.txt` |

## Commit

```bash
git add -A
git commit -m "feat(api): add per-client rate limiting with structured 429s"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **52** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

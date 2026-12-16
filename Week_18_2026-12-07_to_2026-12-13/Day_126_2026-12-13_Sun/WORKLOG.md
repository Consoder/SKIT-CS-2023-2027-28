# Day 126 of 213 — Sunday, 13 December 2026

**Week 18 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Apply the limit to /analyze

- @limiter.limit on the route; test sends limit+1 requests → last one is a structured 429.
- Autouse fixture resets the limiter between tests (shared TestClient = same client key).

## Files changed today

| Change | File |
|---|---|
| modified | `backend/app/api/v1/endpoints/analyze.py` |
| modified | `backend/tests/test_analyze_endpoint.py` |

## Commit

```bash
git add -A
git commit -m "feat(api): enforce ANALYZE_RATE_LIMIT on /analyze"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **53** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

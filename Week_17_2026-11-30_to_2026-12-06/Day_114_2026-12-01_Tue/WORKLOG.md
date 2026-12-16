# Day 114 of 213 — Tuesday, 01 December 2026

**Week 17 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Threat-intel tests — 429 retry

- Test: first VirusTotal call returns 429, second succeeds → result available, exactly 2 calls.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/tests/test_threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "test(threat-intel): rate limit then success is retried"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **45** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

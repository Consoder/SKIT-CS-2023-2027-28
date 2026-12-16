# Day 119 of 213 — Sunday, 06 December 2026

**Week 17 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Threat-intel tests — provider outage

- Test: both providers return 500 on every attempt → no exception, both reported unavailable.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/tests/test_threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "test(threat-intel): persistent 5xx degrades gracefully"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **50** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

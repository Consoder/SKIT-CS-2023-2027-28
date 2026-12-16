# Day 116 of 213 — Thursday, 03 December 2026

**Week 17 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Threat-intel tests — unresolvable host

- Test: resolver returns None → no AbuseIPDB request at all, provider reported unavailable.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/tests/test_threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "test(threat-intel): AbuseIPDB skipped when the host can't be resolved"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **47** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

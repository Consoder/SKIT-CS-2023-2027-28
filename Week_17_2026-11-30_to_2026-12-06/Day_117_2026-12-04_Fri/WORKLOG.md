# Day 117 of 213 — Friday, 04 December 2026

**Week 17 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Per-provider timeout

- A rate-limited VirusTotal retrying past the deadline used to throw away AbuseIPDB's already-available answer. Each provider now has its own timeout.
- Test: slow VirusTotal times out, AbuseIPDB result still returned.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/app/services/threat_intel.py` |
| modified | `backend/tests/test_threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "fix(threat-intel): time out each provider independently"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **48** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

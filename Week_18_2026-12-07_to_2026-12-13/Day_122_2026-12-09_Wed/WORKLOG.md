# Day 122 of 213 — Wednesday, 09 December 2026

**Week 18 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Fix: oversized URL crashed the VirusTotal call

- Battery finding: a 100k-character URL, base64-encoded into the VirusTotal path, raised httpx.InvalidURL — not a RequestError, so it escaped the retry logic. Now caught and treated as 'unavailable'.
- Test: an extremely long URL degrades gracefully.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/app/services/threat_intel.py` |
| modified | `backend/tests/test_threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "fix(threat-intel): treat httpx.InvalidURL as non-retryable"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **51** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

# Day 112 of 213 — Sunday, 29 November 2026

**Week 16 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Threat-intel tests — no keys

- tests/test_threat_intel.py: httpx.MockTransport that fails if called; both providers report unavailable.
- Fake resolver so tests never do real DNS.

## Files changed today

| Change | File |
|---|---|
| added | `backend/tests/test_threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "test(threat-intel): no API keys means no network calls"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **43** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

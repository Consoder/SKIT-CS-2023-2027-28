# Day 115 of 213 — Wednesday, 02 December 2026

**Week 17 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Threat-intel tests — resolved IP

- Test locks in the domain → IP resolution (AbuseIPDB answers 422 for raw domains).

## Files changed today

| Change | File |
|---|---|
| modified | `backend/tests/test_threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "test(threat-intel): AbuseIPDB receives the resolved IP, not the domain"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **46** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

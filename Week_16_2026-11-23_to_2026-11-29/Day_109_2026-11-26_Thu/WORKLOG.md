# Day 109 of 213 — Thursday, 26 November 2026

**Week 16 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — VirusTotal lookup

- _check_virustotal(): URL id = unpadded urlsafe base64 of the URL, GET /api/v3/urls/{id} with x-apikey; skipped when no key.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/app/services/threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "feat(threat-intel): add VirusTotal URL report lookup"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **42** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

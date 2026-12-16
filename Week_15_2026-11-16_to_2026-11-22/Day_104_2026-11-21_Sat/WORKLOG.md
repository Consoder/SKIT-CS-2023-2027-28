# Day 104 of 213 — Saturday, 21 November 2026

**Week 15 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Threat-intel API keys

- Settings: VIRUSTOTAL_API_KEY / ABUSEIPDB_API_KEY — optional on purpose: without keys a provider reports 'unavailable' instead of failing the request.
- .env.example updated.

## Files changed today

| Change | File |
|---|---|
| modified | `backend/.env.example` |
| modified | `backend/app/core/config.py` |

## Commit

```bash
git add -A
git commit -m "feat(config): add optional VirusTotal and AbuseIPDB API keys"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **42** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

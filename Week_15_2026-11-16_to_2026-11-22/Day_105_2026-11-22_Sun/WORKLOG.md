# Day 105 of 213 — Sunday, 22 November 2026

**Week 15 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Threat intel — host → IP resolution

- app/services/threat_intel.py started: AbuseIPDB scores IPs, not domains — resolve_host_to_ip() resolves first (off the event loop), passes raw IPv4 through.

## Files changed today

| Change | File |
|---|---|
| added | `backend/app/services/threat_intel.py` |

## Commit

```bash
git add -A
git commit -m "feat(threat-intel): resolve hostnames to IPs for AbuseIPDB"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **42** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

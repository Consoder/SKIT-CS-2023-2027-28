# Day 118 of 213 — Saturday, 05 December 2026

**Week 17 · Sprint 6 · Task 1** (21-11-2026 → 15-12-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a security analyst, I want VirusTotal & AbuseIPDB integration, so that verdicts are backed by external threat intelligence.

## Today's work — Real threat intel in the pipeline

- get_default_orchestrator() now wires in the real client. THREAT_INTEL_TIMEOUT_SECONDS (2 s): past it the verdict proceeds on features alone, marked timed_out.
- Test: a 5 s threat-intel call is cut off around 0.1 s and the response is still returned.
- Test fixtures now explain why they pin the placeholder pipeline (keeps tests off the real APIs).

## Files changed today

| Change | File |
|---|---|
| modified | `backend/app/core/config.py` |
| modified | `backend/app/services/orchestrator.py` |
| modified | `backend/tests/test_analyze_endpoint.py` |
| modified | `backend/tests/test_orchestrator.py` |

## Commit

```bash
git add -A
git commit -m "feat(orchestrator): use VirusTotal/AbuseIPDB by default with a threat-intel timeout"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **49** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

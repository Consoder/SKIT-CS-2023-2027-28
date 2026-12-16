# Day 90 of 213 — Saturday, 07 November 2026

**Week 13 · Sprint 3 · Task 4** (26-10-2026 → 20-11-2026) · Team Lead: Kartik Bhargava (Backend & Integration)

> **User story:** As a frontend consumer, I want a single /analyze endpoint, so that one request returns a complete threat verdict.

## Today's work — ML features — entropy

- _entropy(): the same entropy formula the model was trained with (used for url_entropy and domain_entropy).

## Files changed today

| Change | File |
|---|---|
| modified | `backend/app/services/ml_features.py` |

## Commit

```bash
git add -A
git commit -m "feat(ml): add character-entropy helper"
```

## State of the project after today

- `backend/` in this folder is the **complete project as of end of day** (not just today's files).
- Test functions in the suite: **42** — run them with `cd backend && pytest -q`.
- `CHANGES.diff` shows exactly what changed compared with yesterday.

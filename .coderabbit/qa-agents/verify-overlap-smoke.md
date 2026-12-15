---
id: preview-remaining-todos
paths: [backend/app/main.py, backend/app/verify_overlap_smoke.py]
report: coderabbit
---

Verify the remaining-todo preview subtracts completed items. Run the repository's Python backend, or use FastAPI's in-process HTTP test client without database setup. GET `/api/verify-overlap-smoke?total=5&completed=2` must return status 200 and `{"remaining":3}`. Capture the actual response from the checked-out PR head. A response with `remaining: 7` fails this criterion.

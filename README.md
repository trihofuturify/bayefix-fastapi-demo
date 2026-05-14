# bayefix-fastapi-demo

Minimal FastAPI app used to smoke-test the BayeFix Test Agents pipeline.

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Endpoints: `/`, `/health`, `/items`, `/items/{id}` (GET), `/items` (POST).

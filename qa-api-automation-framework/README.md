# QA API Automation Framework (Portfolio Project)

A clean, recruiter-friendly project showing **API automation testing** with:
- **FastAPI** sample service (local API you can run)
- **PyTest + Requests** automated API tests
- **Contract-style checks** (schema stability)
- **GitHub Actions CI** to run tests on every push
- Optional **JMeter** performance test placeholder

## Quick Start (Local)

### 1) Run the API
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API is live at: `http://127.0.0.1:8000`  
Health check: `GET /health`

### 2) Run tests
```bash
pip install -r requirements-dev.txt
pytest
```

## Docker
```bash
docker compose up --build
```

## What this demonstrates (resume-ready)
- REST API test automation
- Positive/negative testing (happy path + validation errors)
- Regression-ready test suite
- CI pipeline (GitHub Actions)
- Basic performance testing workflow (JMeter placeholder)

## Endpoints
- `GET /health`
- `GET /users`
- `POST /users`
- `GET /users/{id}`
- `DELETE /users/{id}`

---
If you're a recruiter: this repo shows how I structure test automation, CI, and clean reporting.

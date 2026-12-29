# TruthLens - AI Hallucination Detection

TruthLens checks AI-generated text claim by claim. It splits text into claims,
scores each claim against a trusted knowledge base using TF-IDF style token
overlap, flags risky language, and returns a support score and verdict per claim.

## Stack
- Backend: FastAPI, JWT auth, PBKDF2 password hashing
- Frontend: React, Vite, React Router, 10 pages
- Dataset: 300 labelled samples in dataset/truthlens_dataset.csv
- Tests: backend pytest suite and frontend node tests

## Run backend
    cd backend
    pip install -r requirements.txt
    python run.py

## Run frontend
    cd frontend
    npm install
    npm run dev

## Run tests
    cd backend && python -m pytest tests -q
    cd frontend && npm test

## API
- POST /auth/register, POST /auth/login
- POST /check (Bearer token) - check AI text
- GET /history (Bearer token)
- GET /knowledge, GET /health

# TruthLens Report

## Problem
AI models produce fluent text that can contain false claims (hallucination).
TruthLens checks AI-generated text claim by claim and flags likely hallucinations.

## Method
1. Split text into claims (sentences).
2. Score each claim against a trusted knowledge base using TF-IDF style token overlap (cosine similarity).
3. Penalise contradictions: numbers that disagree with the closest trusted fact, capitalised entities that appear in no trusted fact, and absolute language such as guaranteed or proven fact.
4. Verdict per claim: supported, uncertain, or likely hallucination, with an overall score.

## System
- Backend: FastAPI with JWT auth and PBKDF2 password hashing. Endpoints: register, login, check, history, knowledge, health.
- Frontend: React and Vite with 10 pages (Home, Checker, History, Knowledge, Dataset, Report, Login, Register, About, Help).

## Dataset
300 labelled samples in dataset/truthlens_dataset.csv, 150 supported and 150 hallucination.

## Evaluation on the 300-sample dataset
- Accuracy: 0.850
- Precision: 1.000
- Recall: 0.700
- F1: 0.824
- Confusion: TP 105, FP 0, TN 150, FN 45

## Tests
- Backend: 78 pytest tests passed.
- Frontend: 19 node tests passed.
- Total: 97 tests passed.

## Limitations
The knowledge base is small and hand-written, so claims outside its topics score as uncertain.
The dataset is template-based, so the F1 above is optimistic compared with open-domain text.
Next step would be a larger knowledge base and claim extraction with an NLI model.

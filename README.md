# India.Runs Data & AI Challenge 2026

## Overview

This project ranks candidates for a Senior AI Engineer role using:

- Candidate skills
- Work experience
- Profile quality
- Behavioral signals
- Availability indicators

The system generates a ranked list of the Top 100 candidates.

---

## Files

├── main.py
├── candidates.jsonl
├── requirements.txt
├── README.md
└── submission.csv

---

## Features

### Skill Matching
Scores candidates based on:

- Machine Learning
- Deep Learning
- NLP
- LLMs
- RAG
- Embeddings
- Retrieval Systems
- Ranking Systems
- MLOps
- Cloud Technologies

### Experience Analysis

Prioritizes candidates with:

- 5–9 years experience
- Strong AI engineering background

### Behavioral Signals

Uses:

- GitHub Activity
- Recruiter Response Rate
- Interview Completion Rate
- Search Appearances
- Recruiter Saves

### Availability

Considers:

- Open To Work
- Willingness To Relocate
- Notice Period

---

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

---

## Output

The program generates:

```text
submission.csv
```

containing:

- candidate_id
- rank
- score
- reasoning

---

## Ranking Methodology

Final Score =

Skill Score +
Experience Score +
Profile Score +
Behavioral Score +
Availability Score

Candidates are sorted by score and Top 100 are selected.

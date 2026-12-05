
# VIGILANTIS

### Evidence-Driven Voice Agent Safety Intelligence

VIGILANTIS is a deterministic transcript auditing framework
designed to identify configured safety-policy violations in
autonomous voice-agent conversations.

## Problem Statement

Problem 4 – AI Voice Agent Safety & Invariant Verification.

The system audits conversation transcripts against configurable
safety rules and generates evidence-backed audit reports.

## Features

- Transcript analysis
- Configurable safety policies
- Policy version tracking
- Severity classification
- Evidence extraction
- SQLite audit history
- REST API using FastAPI
- Interactive web dashboard
- Automated tests
- Performance benchmarking

## Architecture

```text
Transcript
    |
Normalizer
    |
Policy Engine
    |
Evidence Generator
    |
Audit Service
    |
SQLite Database
    |
Dashboard / REST API
```

## Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- SQLite
- HTML
- CSS
- JavaScript
- Pytest
- HTTPX
- Docker

## Project Structure

```text
vigilantis/
├── src/
├── policies/
├── data/
├── frontend/
├── tests/
├── benchmarks/
├── README.md
├── SUBMISSION.md
├── requirements.txt
└── Dockerfile
```

## Local Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install pinned dependencies:

```bash
python -m pip install -r requirements.txt
```

## One-Command Sample Execution

After installing dependencies, run:

```bash
python -m src.main --sample
```

The application audits the bundled sample transcripts,
stores results in SQLite and prints an audit summary.

## Run the Dashboard

```bash
python -m src.main
```

Open:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## Run Automated Tests

```bash
python -m pytest -q
```

## Run Performance Benchmark

```bash
python -m benchmarks.benchmark
```

## Docker Execution

Build the image:

```bash
docker build -t vigilantis .
```

Run sample evaluation:

```bash
docker run --rm vigilantis
```

## Current Limitations

The initial policy engine uses deterministic phrase matching.
It does not claim complete semantic understanding of conversations.

False positives and false negatives are possible. Results are
evidence-based flags for review, not definitive legal or
compliance determinations.

The benchmark measures local audit-engine execution rather
than validated production-scale capacity.

## Competition

Yubi Engineering Campus Challenge

Problem 4 – AI Voice Agent Safety & Invariant Verification

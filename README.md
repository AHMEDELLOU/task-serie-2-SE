# SE Sz1 Sem2 25/26 – Task Series 1  
## FastAPI ML API, Testing (PyTest & CI), and LLM API

This repository contains the complete implementation for **Semester 2 – Task Series 1** of the Software Engineering program.  
The project demonstrates how to build an API for a machine learning model, test it automatically, and expose an API for an LLM, following the teacher’s requirements.

---

## 📌 Project Objectives

The main objectives of this task series are:
- Learn how to create an API for a **machine learning model** using FastAPI
- Learn how to **test APIs** using PyTest
- Configure **automatic test execution** using GitHub Actions
- Create an API endpoint for an **LLM**
- Prepare the foundation for future **AI-Agent development**

---

## 🧠 Task Coverage (Teacher Requirements)

This project fully satisfies the following requirements:

### Part 1 – AI Model Flow (Non-LLM)
- API created using **FastAPI**
- Endpoint for ML model inference
- Deployed as a REST API
- `requirements.txt` included
- Hosted in a GitHub repository

### Part 2 – Testing & CI
- Automated tests written using **PyTest**
- Tests stored inside the `tests/` directory
- **GitHub Actions** configured to run tests automatically on every push and pull request

### Part 3 – LLM Flow
- API endpoint for LLM interaction
- Accepts chat-style input
- Returns a generated response
- Implemented as a lightweight mock to demonstrate API flow

### Part 4 – Lightweight LLM Evaluation (Conceptual)
- LLMs evaluated based on:
  - Reasoning ability
  - Hallucination proneness
  - Instruction following
- Concepts of **MCP** and **A2A** considered for future AI-Agent tasks

---

## 🗂 Project Structure

SE_Sz1_Sem2_TS1_ApiTests_LLM/
│
├── app/
│ ├── init.py
│ ├── main.py # FastAPI application
│ ├── model.py # ML model logic (non-LLM)
│ ├── llm_client.py # LLM logic (mocked)
│ ├── schemas.py # Pydantic schemas
│ └── settings.py
│
├── tests/
│ ├── conftest.py # Test configuration (PYTHONPATH fix)
│ ├── test_health.py # Health endpoint test
│ ├── test_ml.py # ML API tests
│ └── test_llm.py # LLM API tests
│
├── .github/
│ └── workflows/
│ └── tests.yml # GitHub Actions CI
│
├── requirements.txt
└── README.md
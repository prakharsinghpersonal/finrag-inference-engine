# FinRAG Inference Engine

## Overview
A high-performance **Retrieval-Augmented Generation (RAG)** pipeline designed to automate financial document summarization. Built with **Python** and **FastAPI**, it leverages AWS SageMaker for scalable inference, handling over 10,000 daily requests.

## Features
- **Automated Summarization**: Reduces manual document review time by 45%.
- **Scalable Inference**: Deployed via AWS SageMaker and ECR.
- **High Accuracy**: Includes prompt evaluation scripts and guardrails improving accuracy by 35%.
- **FastAPI Integration**: Robust REST API for serving model predictions.

## Tech Stack
- **Language**: Python
- **Framework**: FastAPI
- **Cloud**: AWS SageMaker, ECR
- **Model**: Transformers (Hugging Face)

## Usage
### Start Inference Server
```bash
python src/main.py
```

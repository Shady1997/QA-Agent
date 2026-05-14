# 🌐 Follow Me

- 🐙 GitHub: https://github.com/Shady1997
- 💼 LinkedIn: https://www.linkedin.com/in/shady-ahmed97/
- 🚀 Upwork: https://www.upwork.com/freelancers/~0139335943dc93beb9

# AI QA Agent — Complete User Guide

# Overview

This AI QA Agent is an enterprise-style autonomous QA analysis framework.

It can:

* Convert SRS/BRD/API documents to markdown
* Build a local RAG knowledge base
* Analyze requirements
* Detect risks
* Analyze APIs
* Analyze security issues
* Generate QA scenarios
* Generate test cases
* Publish issues to Jira
* Support multi-agent execution
* Use local Ollama LLMs (100% free)

---

# Architecture Overview

```text
Documents
   ↓
Markdown Conversion
   ↓
RAG Vector Database
   ↓
Hybrid Retrieval
   ↓
AI QA Agents
   ↓
Scenarios + Test Cases
   ↓
Jira/Xray Publishing
```

---

# System Requirements

## Minimum Requirements

| Component | Minimum               |
| --------- | --------------------- |
| RAM       | 8 GB                  |
| CPU       | 4 Cores               |
| Storage   | 15 GB Free            |
| Python    | 3.11+                 |
| OS        | Windows / Linux / Mac |

---

# Recommended Requirements

| Component | Recommended |
| --------- | ----------- |
| RAM       | 16 GB       |
| CPU       | 8 Cores     |
| Storage   | SSD         |
| GPU       | Optional    |

---

# STEP 1 — Install Python

Download Python:

* [https://www.python.org/downloads/](https://www.python.org/downloads/)

Verify installation:

```bash
python --version
```

Expected:

```bash
Python 3.11.x
```

---

# STEP 2 — Install UV Package Manager

Install UV:

```bash
pip install uv
```

Verify:

```bash
uv --version
```

---

# STEP 3 — Install Ollama

Download Ollama:

* [https://ollama.com/download](https://ollama.com/download)

Verify:

```bash
ollama --version
```

---

# STEP 4 — Pull AI Models

## Lightweight Model (Recommended)

```bash
ollama pull qwen2.5:3b
```

## Stronger Model

```bash
ollama pull qwen2.5:7b
```

## Embedding Model

```bash
ollama pull nomic-embed-text
```

---

# STEP 5 — Create Virtual Environment

Inside project folder:

```bash
uv venv
```

Activate environment:

## Windows

```bash
.venv\Scripts\activate
```

## Linux/Mac

```bash
source .venv/bin/activate
```

---

# STEP 6 — Install Dependencies

Create:

```text
requirements.txt
```

Add:

```txt
langgraph
langchain
langchain-community
langchain-core
langchain-ollama
langchain-text-splitters
langchain-chroma

ollama

chromadb
faiss-cpu
rank-bm25

sentence-transformers
tiktoken

python-docx
pymupdf
markdownify
beautifulsoup4
html2text
markdown
unstructured

jira
atlassian-python-api
requests

python-dotenv
pydantic
typing-extensions
pyyaml

pandas
numpy
openpyxl

faker
jinja2
tabulate

tqdm
rich
colorama
watchdog

pytest
pytest-html
allure-pytest
requests-toolbelt

playwright
selenium

locust
```

Install:

```bash
uv pip install -r requirements.txt
```

---

# STEP 7 — Install Playwright Browsers

```bash
playwright install
```

---

# STEP 8 — Create Project Structure

```text
qa-agent/
│
├── app/
│   ├── main.py
│   ├── graph.py
│   ├── state.py
│   │
│   ├── nodes/
│   ├── rag/
│   ├── jira/
│   ├── converters/
│   ├── markdown/
│   ├── outputs/
│   └── utils/
│
├── resources/
├── requirements.txt
└── .env
```

---

# STEP 9 — Configure Environment Variables

Create:

```text
.env
```

Add:

```env
OLLAMA_MODEL=qwen2.5:3b
OLLAMA_BASE_URL=http://localhost:11434

JIRA_URL=https://YOUR_DOMAIN.atlassian.net
JIRA_EMAIL=your@email.com
JIRA_API_TOKEN=YOUR_TOKEN
JIRA_PROJECT=YOUR_PROJECT_KEY
```

---

# STEP 10 — Generate Jira API Token

Open:

* [https://id.atlassian.com/manage-profile/security/api-tokens](https://id.atlassian.com/manage-profile/security/api-tokens)

Create token.

Copy into:

```env
JIRA_API_TOKEN=...
```

---

# STEP 11 — Add Documents

Put your files inside:

```text
resources/
```

Supported:

* .docx
* .pdf
* .txt
* .md
* HTML

Example:

```text
resources/
├── SRS.docx
├── BRD.pdf
├── APIs.docx
└── AcceptanceCriteria.docx
```

---

# STEP 12 — Run AI QA Agent

## Run All Agents

```bash
python -m app.main
```

---

# STEP 13 — Force Vector DB Rebuild

```bash
python -m app.main --rebuild
```

---

# STEP 14 — Run Specific Agents

## Requirement Analyst Only

```bash
python -m app.main requirement_analyst
```

## Security + API Agents

```bash
python -m app.main security_analyst api_analyst
```

## Generate Scenarios Only

```bash
python -m app.main generate_scenarios
```

---

# Available Agents

| Agent               | Purpose                |
| ------------------- | ---------------------- |
| requirement_analyst | Analyze requirements   |
| risk_analyst        | Detect risks           |
| security_analyst    | Detect security issues |
| api_analyst         | Analyze APIs           |
| generate_scenarios  | Generate QA scenarios  |
| generate_testcases  | Generate QA test cases |
| publish_jira        | Create Jira tasks      |
| analyze_story       | Analyze Jira stories   |

---

# How RAG Works

The system uses:

* ChromaDB
* Embeddings
* Hybrid Search
* Metadata Filtering

Flow:

```text
Documents
→ Chunks
→ Embeddings
→ Vector Database
→ Retrieval
→ LLM Context
→ QA Analysis
```

---

# Metadata Filtering

The system automatically detects sections:

| Section Type  | Example             |
| ------------- | ------------------- |
| security      | JWT/authentication  |
| api           | endpoints/responses |
| payment       | transactions        |
| functional    | workflows           |
| performance   | load/stress         |
| mobile        | iOS/android         |
| accessibility | WCAG                |

---

# Jira Publishing

Generated test cases can automatically:

* Create Jira tasks
* Add labels
* Set priorities
* Link future Xray tests

---

# Example Execution

```bash
python -m app.main
```

Expected Output:

```text
AI QA AGENT STARTED

STEP 1 — Converting Resources
STEP 2 — Preparing Vector Database
STEP 3 — Running QA Workflow

[START] Requirement Analysis
[END] Requirement Analysis

[START] Security Analysis
[END] Security Analysis

Created Jira Tickets: 15
```

---

# Output Files

Recommended outputs:

```text
outputs/
├── requirement_analysis.md
├── risk_analysis.md
├── security_analysis.md
├── api_analysis.md
├── scenarios.md
├── testcases.md
├── traceability_matrix.md
└── execution_summary.json
```

---

# Traceability Matrix

The system can map:

```text
Requirement
   ↓
Scenario
   ↓
Test Case
   ↓
Jira Ticket
```

---

# Recommended Ollama Models

| Model            | RAM Needed | Recommendation          |
| ---------------- | ---------- | ----------------------- |
| qwen2.5:3b       | 4-6 GB     | Best for most users     |
| qwen2.5:7b       | 8-12 GB    | Better analysis quality |
| deepseek-r1:1.5b | Low        | Lightweight fallback    |

---

# Troubleshooting

# Error: model requires more memory

Use smaller model:

```env
OLLAMA_MODEL=qwen2.5:3b
```

---

# Error: vectorstore rebuild every run

Ensure:

```python
force_rebuild=False
```

---

# Error: Jira authentication failed

Verify:

* Jira URL
* Email
* API Token
* Project Key

---

# Error: Chroma missing

Install:

```bash
uv pip install chromadb
```

---

# Error: Playwright browsers missing

Run:

```bash
playwright install
```

---

# Recommended Future Improvements

## Next Enterprise Features

* Xray integration
* CI/CD integration
* autonomous regression planning
* report generation
* traceability matrix export
* quality reviewer agent
* accessibility agent
* performance agent
* automation candidate detection
* mobile testing agent

---

# Recommended Enterprise Workflow

```text
Upload SRS
    ↓
RAG Ingestion
    ↓
Requirement Analysis
    ↓
Risk Analysis
    ↓
Security Analysis
    ↓
Scenario Generation
    ↓
Test Case Generation
    ↓
Jira/Xray Publishing
    ↓
Release Signoff
```

---

# Best Practices

## Recommended

* Use small chunks (1000-1500)
* Use embedding caching
* Use metadata filtering
* Run agents independently
* Validate AI outputs manually
* Review generated test cases

---

# Performance Optimization

## Recommended Settings

```python
chunk_size=1500
chunk_overlap=200
```

---

# Security Recommendations

Never commit:

```text
.env
```

Add to:

```text
.gitignore
```

---

# Git Ignore

```text
.venv/
__pycache__/
.env
app/rag/vectorstore/
outputs/
```

---

# Final Notes

This project is now capable of becoming:

* AI QA Copilot
* Autonomous QA Platform
* Requirement Intelligence Engine
* Enterprise QA RAG System
* AI Test Generation Platform

The strongest next improvements are:

1. structured outputs
2. traceability matrix
3. report generation
4. Xray integration
5. quality review agent

---

# END

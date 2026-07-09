# Telegram RAG Bot

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![aiogram](https://img.shields.io/badge/aiogram-3.x-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-In%20Development-orange)

A production-oriented Telegram bot that answers user questions **exclusively** using uploaded documents through a Retrieval-Augmented Generation (RAG) pipeline.

Unlike a traditional chatbot, this project is designed to minimize hallucinations by restricting the language model to information retrieved from the document collection. If the answer cannot be found in the uploaded materials, the bot explicitly informs the user instead of generating unsupported information.

---

# Features

* 📄 Document-based question answering
* 🤖 Telegram Bot built with **aiogram 3**
* 🧠 Retrieval-Augmented Generation (RAG)
* 🔍 Semantic vector search
* 📚 Support for legal documents, regulations, manuals and internal documentation
* ⚡ Modern Python 3.13 codebase
* 🛠 Production-ready project architecture
* 🧪 Automated code quality checks
* 🔒 Environment-based configuration
* 📦 Easily replaceable LLM provider

---

# Project Goals

The main objective of this project is to provide accurate answers based only on a predefined document collection.

The language model is **not** treated as a source of knowledge. Instead, it serves as a reasoning engine that summarizes and explains the information retrieved from indexed documents.

This significantly reduces hallucinations and makes the bot suitable for knowledge bases, regulations, internal documentation, FAQs and similar use cases.

---

# Project Structure

```text
telegram-rag-bot/

├── app/
│   ├── bot/
│   ├── config/
│   ├── database/
│   ├── llm/
│   ├── rag/
│   ├── services/
│   ├── storage/
│   ├── utils/
│   └── main.py
│
├── docs/
├── tests/
│
├── README.md
├── pyproject.toml
├── requirements.txt
└── ...
```

---

# Architecture

```text
Telegram User
       │
       ▼
Telegram Bot
       │
       ▼
Message Handler
       │
       ▼
RAG Pipeline
       │
 ┌─────┴────────┐
 │              │
 ▼              ▼
Retriever   Vector Database
 │
 ▼
Relevant Chunks
 │
 ▼
LLM
 │
 ▼
Final Answer
```

---

# Technology Stack

| Category           | Technology                 |
| ------------------ | -------------------------- |
| Language           | Python 3.13                |
| Telegram Framework | aiogram 3                  |
| Vector Database    | ChromaDB                   |
| Embeddings         | Sentence Transformers      |
| LLM                | Hugging Face Inference API |
| Configuration      | Pydantic Settings          |
| HTTP Client        | httpx                      |
| Logging            | Loguru                     |
| Formatter          | Ruff                       |
| Testing            | pytest                     |

---

# Getting Started

## Clone the repository

```bash
git clone https://github.com/your-username/telegram-rag-bot.git
cd telegram-rag-bot
```

## Create a virtual environment

```bash
python -m venv .venv
```

## Activate it

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Configure environment variables

Copy:

```text
.env.example
```

to

```text
.env
```

and provide the required values.

## Run the bot

```bash
python -m app.main
```

---

# Development Workflow

This project uses:

* Ruff
* pre-commit
* EditorConfig
* Git hooks
* pytest

Before every commit, automatic quality checks are executed to ensure consistent code style and prevent common mistakes.

---

# Roadmap

## Stage 1

* Project infrastructure
* Configuration
* Documentation

## Stage 2

* Telegram Bot
* Routing
* Logging

## Stage 3

* Document indexing
* Embeddings
* Vector database

## Stage 4

* Retrieval pipeline
* LLM integration
* Prompt engineering

## Stage 5

* Docker support
* CI/CD
* Unit tests
* Performance optimization

---

# License

This project is distributed under the MIT License.

See the LICENSE file for details.

---

# Disclaimer

This project is intended for educational and portfolio purposes.

When used with legal, medical or other high-risk documents, responses should always be verified by qualified professionals.

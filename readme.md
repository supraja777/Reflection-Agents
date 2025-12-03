# 📝 Reflective Essay Generator

[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python\&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-Core-purple)](https://www.langchain.com/)
[![Groq](https://img.shields.io/badge/Groq-LLM-orange)](https://www.groq.com/)

A **self-improving essay generation pipeline** that generates essays, critiques them, and iteratively improves drafts through a reflection loop until a polished final output is achieved. Perfect for automated writing, tutoring, and content refinement tasks.

---

## ✨ Features

* 🖋 **Iterative Essay Generation** – Refines drafts through multiple cycles
* 🧠 **Reflection & Critique** – Provides structured feedback on clarity, depth, and style
* 🔄 **Role Reversal** – Uses human-AI role switching for better critique integration
* 📊 **State Tracking** – Tracks message history and manages workflow with conditional routing
* ⚡ **Asynchronous Workflow** – Fully async for efficiency and scalability

---

## 💻 Tech Stack

* **LangGraph** – State-aware graph orchestration
* **LangChain Core** – Prompt and message handling
* **Groq LLM (Llama 3.3-70B)** – Large language model for generation and reflection
* **Python 3.13** – Programming language
* **Dotenv** – Environment variable management

---

## 🔁 Workflow Overview

```mermaid
stateDiagram-v2
    [*] --> Generate
    Generate --> Reflect: critique required
    Reflect --> Generate: improved draft
    Generate --> [*]: stopping condition met
```

---

## 🎯 Purpose

This project demonstrates how **agentic, self-correcting LLM workflows** can generate high-quality essays through iterative reasoning, critique integration, and automated refinement.

---
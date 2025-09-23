# LLM and Agentic AI experiments

This repository contains a collection of notebooks documenting hands-on experiments with AI tools.

## Prerequisites

1. Install Python 3.9+ 
2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On macOS/Linux
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

4. Configure API Keys:
- OpenAI API key (for OpenAI examples)
- LangSmith API key (optional, for tracing)
- Ollama running locally (for Ollama examples)

## Jupyter Notebook Setup

1. Select Kernel: 
   - Click "Select Kernel" in the top right
   - Choose "Python Environments"
   - Select the `.venv` virtual environment you created

## Notebooks Overview

### 1. langchain_rag_tutorial_part_1.ipynb
- Basic RAG implementation using LangChain and LangGraph
- Uses OpenAI for embeddings and LLM
- Demonstrates use of LangGraph
- Includes LangSmith integration for tracing

### 2. langchain_simple_rag.ipynb  
- Simpler RAG implementation without LangGraph
- Shows both Direct OpenAI and Ollama integration
- Includes custom prompt templates


# Semantic RAG Engine for Complex, Long-Form Audio Discourse

A specialized Retrieval-Augmented Generation (RAG) pipeline engineered to perform deep semantic search, context retrieval, and synthesis over highly abstract, long-form audio transcripts. 

*While traditional RAG systems excel at structured corporate documents, this project explores the technical boundaries of handling non-linear, metaphorical, and deeply conceptual human discourse—benchmarked against a multi-hour audio lecture series.*

## Tech Stack
* Language/Framework: Python 3.12 (necessary for CUDA Support for your GPU)
* Environment & Package Manager: uv (Fast, Rust-backed dependency management)
* LLM: Llama 3.1 (Local Open-Source Inference)
* Vector Processing: Custom-generated embeddings pipeline
* Audio Intelligence: OpenAI Whisper (Local Speech-to-Text)

## Key Technical Features

### 1. Custom Embeddings Pipeline
Instead of relying on heavy third-party paid APIs, this system implements a custom embedding generation pipeline locally to vectorize processed audio text and build the mathematical semantic search space.

### 2. Local Open-Source LLM Integration
Utilizes Llama 3.1 for text synthesis and semantic context evaluation, keeping the entire pipeline private, locally run, and free from API token costs.

### 3. Semantic Context Preservation
Instead of splitting text arbitrarily by strict character counts, the processing pipeline focuses on preserving contextual fragments, ensuring that heavy metaphors and conceptual links remain intact within the vector space.

### 4. Contextual Retrieval & Anti-Hallucination
Optimized prompt engineering restricts the model from synthesizing ideas outside the source transcripts, forcing it to ground its answers strictly within the retrieved semantic chunks.



## Installation & Setup

This project uses uv for dependency and environment management.

1. Clone the repository:
```bash
   git clone [https://github.com/TechWizard-007/RAG_Project.git](https://github.com/TechWizard-007/RAG_Project.git)
   cd RAG_Project
```

Create a virtual environment and install dependencies instantly:

```bash
   uv sync
```


Run the Pipeline:

```bash
   uv run python processIncoming.py
```


### DEMO VIDEO

[![Watch the Demo](https://img.shields.io/badge/▶_Watch-Demo_Video-red?style=for-the-badge&logo=googledrive)](https://drive.google.com/file/d/1jO2b7FvaTm75nsET2E16VK_pG3w8k97C/view)

https://github.com/user-attachments/assets/fcf8924b-7afe-4701-a828-15a34d999ac0

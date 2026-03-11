# RAG Search Engine

[![Python Version](https://img.shields.io/badge/python-3.14%2B-blue.svg)](https://www.python.org/downloads/)
[![Package Manager: uv](https://img.shields.io/badge/package%20manager-uv-purple.svg)](https://github.com/astral-sh/uv)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Status: Experimental](https://img.shields.io/badge/status-experimental-yellow.svg)]()

> A Retrieval-Augmented Generation (RAG) System architecture in its foundational stage.

Welcome to the **RAG Search Engine** project! The end goal of this project is to build an industrial-grade RAG pipeline capable of fetching, reasoning over, and chatting about a specific knowledge base. 

Currently, the system is in **Phase 1 (Data Preprocessing & Keyword Search)**, establishing the solid ground necessary for advanced hybrid-search retrieval logic before integrating deep learning models, embeddings, and vector databases. 

---

## 🎯 Architecture & Roadmap

The journey to a complete RAG system is split into multiple iterative phases. Here is where the project currently stands:

- [x] **Phase 1: Preprocessing & Basic Retrieval (Current)**
  - Dataset tokenization and text normalization.
  - Implement comprehensive stopwords filtering.
  - Basic Keyword Matching algorithm to demonstrate end-to-end data flow.
- [ ] **Phase 2: Advanced Search Mechanisms**
  - BM25 and TF-IDF term frequency models.
  - Support for multi-field and weighted searching.
- [ ] **Phase 3: Semantic Embeddings & Vector DB**
  - Integrate embedding models (e.g., OpenAI `text-embedding-3-small` or local HuggingFace models).
  - Setup a Vector Store (e.g., Pinecone, Qdrant, Chroma).
  - Implement Dense Retrieval and Hybrid Search strategies (Dense + Sparse).
- [ ] **Phase 4: LLM Generation**
  - Route retrieved context to Large Language Models.
  - Add chunking, prompt templating, and chat history management.
  - Streaming responses and conversational UI.

---

## 🛠️ Tech Stack & Dependencies

- **Language:** Python `^3.14`
- **Dependency Management:** [uv](https://github.com/astral-sh/uv)
- **Core Dependencies:**
  - `nltk` (for upcoming advanced NLP tasks)

---

## 📁 Repository Structure

```text
rag-search-engine/
├── cli/
│   └── keyword_search_cli.py  # Primary CLI entry point for executing searches
├── data/
│   ├── movies.json            # Knowledge base data (target dataset)
│   └── stopwords.txt          # Filter words config for improved precision
├── pyproject.toml             # Python metadata and dependencies
├── uv.lock                    # Dependency lockfile managed by uv
└── README.md                  # Project documentation (You are here!)
```

---

## 🚀 Getting Started

### Prerequisites

Ensure you have Python `3.14+` installed. We highly recommend using `uv` to manage the project dependencies quickly.

```bash
# Install uv (if you haven't already)
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Installation

1. **Clone the repository** (if you haven't locally):
   ```bash
   git clone https://github.com/<your-username>/rag-search-engine.git
   cd rag-search-engine
   ```

2. **Sync the project dependencies** utilizing `uv`:
   ```bash
   uv sync
   ```

3. **Verify Data Files**:
   Ensure `data/movies.json` and `data/stopwords.txt` are populated with your custom knowledge base data.

---

## 💻 Usage (Phase 1)

At this stage, you can utilize the CLI application to perform query filtering against the dataset. The system dynamically pulls your `stopwords.txt` to ignore empty relational terms (e.g., 'the', 'is', 'at') and outputs highly relevant dictionary matches based entirely on keyword presence.

**Run the search tool**:

```bash
# From the project root, simply specify your query inside quotes
python3 cli/keyword_search_cli.py search "the batman"
```

**Expected Example Output:**

```console
Searching for: the batman
1. Batman: Arkham Knight
2. Superman/Batman: Public Enemies
3. Lego Batman: The Movie - DC Super Heroes Unite
4. Batman & Mr. Freeze: SubZero
5. Batman
```

*(Notice how the query appropriately ignored "the" based on the preprocessing layer and directly locked onto relevant entries!)*

---

## 🤝 Contributing

Contributions are welcome as we scale into the advanced vector-powered milestones! Please read the `CONTRIBUTING.md` (coming soon) before submitting any PRs. 

Ensure your code is properly typed, well-commented, and includes appropriate docstrings for major functions. 

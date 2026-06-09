# LangGraph RAG

A Corrective RAG (CRAG) pipeline built with LangGraph. The system retrieves documents from a vector store, checks if they are relevant, and falls back to web search when they are not.

## How it works

When you ask a question, the graph does the following:

1. **Router** — decides if the question should go to the vector store or directly to web search
2. **Retrieve** — pulls documents from Chroma using the question
3. **Grade documents** — checks each document for relevance, irrelevant ones are filtered out
4. **Web search** — if any document was irrelevant, Tavily search runs to fill the gap
5. **Generate** — GPT creates an answer using the documents
6. **Hallucination check** — verifies the answer is grounded in the documents
7. **Answer check** — verifies the answer actually addresses the question

If the answer fails either check, the graph loops back and tries again.

![graph](graph.png)

## Project structure

```
LangGraph/
├── graph/
│   ├── chains/
│   │   ├── answer_grader.py        # checks if answer addresses the question
│   │   ├── generation.py           # generation chain
│   │   ├── hallucination_grader.py # checks if answer is grounded in documents
│   │   ├── retrieval_grader.py     # checks document relevance
│   │   └── router.py              # routes question to vectorstore or web
│   ├── nodes/
│   │   ├── generate.py            # generate node
│   │   ├── grade_documents.py     # grade documents node
│   │   ├── retrieve.py            # retrieve node
│   │   └── web_search.py          # web search node
│   ├── graph.py                   # graph definition and compilation
│   ├── node_constants.py          # node name constants
│   └── state.py                   # graph state definition
├── ingestion.py                   # loads URLs and builds the vector store
├── main.py                        # entry point
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/FurkanGaziDinler/LangGraph-RAG.git
cd LangGraph-RAG
```

**2. Create a virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Mac/Linux
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up environment variables**
```bash
cp .env.example .env
```
Open `.env` and fill in your API keys.

```
OPENAI_API_KEY=...
LANGCHAIN_API_KEY=...
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=...
TAVILY_API_KEY=...
```

**5. Build the vector store**
```bash
python ingestion.py
```
This loads three blog posts from Lilian Weng's site (agents, prompt engineering, adversarial attacks on LLMs) and saves them to a local Chroma database.

**6. Run**
```bash
python main.py
```

## Data sources

The vector store is built from these articles:

- [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/)
- [Prompt Engineering](https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/)
- [Adversarial Attacks on LLMs](https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/)

Questions about these topics go to the vector store. Everything else goes to web search.

## Requirements

- Python 3.10+
- OpenAI API key
- Tavily API key
- LangSmith API key (optional, for tracing)

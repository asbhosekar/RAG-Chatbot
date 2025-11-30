# RAG Chatbot (Streamlit)

A lightweight Retrieval-Augmented Generation (RAG) demo built with Streamlit, LangChain, FAISS, and OpenAI/Anthropic models. The app lets you upload a PDF, creates embeddings for document chunks, stores them in a FAISS index, and answers user questions by combining retrieved context with an LLM.

**Primary goals:**
- Rapid local prototyping of RAG workflows
- Minimal, easy-to-read code for learning and extension
- Support for OpenAI (embeddings + GPT) and Anthropic Claude (LLM)

**Repository layout**
- `chatbot1.py`: Streamlit web app — upload PDFs, ask questions, view answers
- `test_pipeline.py`: CLI-style test that runs the same pipeline on `sample.pdf`
- `sample.pdf`: Small example PDF used for testing
- `.env.example`: Template for local secrets
- `requirements.txt`: Pin minimal dependencies for development

Getting started (local)
1. Create and activate a virtual environment (Windows PowerShell example):

```powershell
# create venv if you don't have one
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# install dependencies
pip install -r requirements.txt
```

2. Configure secrets
- Create a `.env` file in the project root (copy `.env.example`) and add your keys:

```
OPENAI_API_KEY=sk-...
# optional if using Anthropic
# ANTHROPIC_API_KEY=claude-...
```

3. Run the Streamlit app:

```powershell
python -m streamlit run chatbot1.py
```

4. (Optional) Run the test pipeline to validate end-to-end behavior:

```powershell
python test_pipeline.py
```

How it works (high level)
- Upload a PDF via the Streamlit sidebar
- Extract text from each page and split into overlapping chunks
- Generate embeddings (OpenAI Embeddings) and build a FAISS vector store
- At query time, perform a similarity search and pass the top contexts + question to the selected LLM (OpenAI or Anthropic) to produce an answer

Security and secrets
- Do NOT commit your `.env` file. `.gitignore` already excludes `.env`.
- Rotate API keys if they were shared publicly.
- For team projects, use a secrets manager or CI/CD secret store (GitHub Actions secrets, Azure Key Vault, AWS Secrets Manager).

Troubleshooting
- "Missing OPENAI_API_KEY": ensure `.env` exists and Streamlit was restarted after editing it, or export the variable into your session:

```powershell
$env:OPENAI_API_KEY = "sk-..."
```

- Rate limit / quota errors: check usage on your provider dashboard and consider using smaller embedding batch sizes or a paid plan.

Next steps and suggestions
- Add unit tests and CI (GitHub Actions) to run `test_pipeline.py` or linting on PRs
- Add a small demo dataset and example queries for faster manual testing
- Add deployment instructions for Streamlit Cloud, Heroku, or a containerized service

Contributing
- Open issues and PRs welcome. For changes involving secrets or credentials, use environment variables and never commit keys.

Contact / Support
- If you want help deploying the app, adding CI, or improving the prompt/chain logic, tell me which direction you'd like to go and I can implement it.

---
Files changed in this repo are tracked; remember to keep secrets out of version control.
# RAG Chatbot (Streamlit)

This repository contains a simple Retrieval-Augmented Generation chatbot built with Streamlit, LangChain, FAISS and OpenAI/Anthropic LLMs.

Quick start

1. Create a virtualenv and install dependencies:

```powershell
C:/Zero_to_agentic/chatbotv1/chatbotv1/.venv/Scripts/python.exe -m pip install -r requirements.txt
```

2. Create a `.env` file from `.env.example` and add your keys (do not commit `.env`):

```
OPENAI_API_KEY=sk-...
# ANTHROPIC_API_KEY=claude-...
```

3. Run the app:

```powershell
C:/Zero_to_agentic/chatbotv1/chatbotv1/.venv/Scripts/python.exe -m streamlit run "c:\Zero_to_agentic\chatbotv1\chatbotv1\chatbot1.py"
```

Files

- `chatbot1.py` — main Streamlit app
- `test_pipeline.py` — standalone test script that runs the RAG pipeline for `sample.pdf`
- `sample.pdf` — small sample PDF created for testing

Security

- `.env` is in `.gitignore` to avoid committing secrets. Rotate any keys if they were exposed.

Pushing to GitHub

I initialized a local repository and created an initial commit. To push to GitHub, add a remote and push:

```powershell
# add remote (replace URL)
git remote add origin https://github.com/<your-username>/<repo-name>.git
git branch -M main
git push -u origin main
```

If you'd like, I can add the remote and push for you — provide the repo URL and confirm you want me to push. Alternatively, run the commands above locally (you'll be prompted for credentials or use a PAT/SSH key).
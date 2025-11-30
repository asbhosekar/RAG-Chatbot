# test_pipeline.py
# This script runs the same pipeline as the app for a single PDF and a test query.
# It prints outputs and handles OpenAI/Anthropic errors gracefully.

from dotenv import load_dotenv
load_dotenv()
import os
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

import openai
from openai import RateLimitError, OpenAIError

OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY')

print('OPENAI_API_KEY present' if OPENAI_API_KEY else 'OPENAI_API_KEY missing')
print('ANTHROPIC_API_KEY present' if ANTHROPIC_API_KEY else 'ANTHROPIC_API_KEY missing')

pdf_path = 'sample.pdf'
reader = PdfReader(pdf_path)
text = ''
for p in reader.pages:
    page_text = p.extract_text() or ''
    text += page_text + "\n"

print('\n--- Extracted text snippet ---')
print(text[:400])

# split
splitter = RecursiveCharacterTextSplitter(separators='\n', chunk_size=1000, chunk_overlap=150, length_function=len)
chunks = splitter.split_text(text)
print('\nChunks count:', len(chunks))

# embeddings and vectorstore
try:
    embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
    vector_store = FAISS.from_texts(chunks, embeddings)
    print('Embeddings and FAISS store created')
except RateLimitError as e:
    print('Rate limit / quota error while creating embeddings:', e)
    raise SystemExit(1)
except OpenAIError as e:
    print('OpenAI API error while creating embeddings:', e)
    raise SystemExit(1)
except Exception as e:
    print('Unexpected error while creating embeddings/vectorstore:', e)
    raise

# similarity search
query = 'What is Python?'
match = vector_store.similarity_search(query, k=3)
print('\nTop matches (page_content snippets):')
for i, doc in enumerate(match, 1):
    print(f'-- match {i} --')
    print(doc.page_content[:300])

# Combine and call OpenAI responses API for an answer (fallback approach)
context = '\n\n'.join([d.page_content for d in match])
prompt = f"Use the following context to answer the question. If you can't find the answer in the context, say so.\n\nContext:\n{context}\n\nQuestion: {query}\n\nAnswer:" 

# Try calling OpenAI Responses API (will use environment key)
try:
    if OPENAI_API_KEY:
        # Using the new openai module client
        from openai import OpenAI
        client = OpenAI()
        resp = client.responses.create(
            model='gpt-3.5-turbo',
            input=prompt,
            max_tokens=300
        )
        # Response parsing depends on response shape
        text_out = ''
        # responses can have .output[0].content etc. Try common paths:
        if hasattr(resp, 'output'):
            # new Responses API
            for item in resp.output:
                if isinstance(item, dict) and 'content' in item:
                    for c in item['content']:
                        if c.get('type') == 'output_text':
                            text_out += c.get('text', '')
        if not text_out:
            # fallback to string conversion
            text_out = str(resp)
        print('\n--- Model Answer ---')
        print(text_out)
    else:
        print('\nNo OPENAI_API_KEY available for LLM call; skipping LLM step.')
except RateLimitError as e:
    print('LLM Rate limit / quota exceeded:', e)
except OpenAIError as e:
    print('OpenAI API error during LLM call:', e)
except Exception as e:
    print('Unexpected error during LLM call:', e)

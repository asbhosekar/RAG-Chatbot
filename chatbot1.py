# pip install streamlit pypdf2 langchain faiss-cpu openai langchain_community tiktoken langchain_anthropic
#streamlit run ./chatbotv1/chatbot1.py

import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

import os
from dotenv import load_dotenv
load_dotenv()
import openai
from openai import OpenAIError, RateLimitError

# ==================== API KEYS ====================
# Set these environment variables or paste your keys below:
# Option 1: Set OPENAI_API_KEY for GPT-3.5-turbo
# Option 2: Set ANTHROPIC_API_KEY for Claude

OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY')

# ==================== PASTE YOUR CLAUDE KEY HERE ====================
# If you don't have ANTHROPIC_API_KEY set as an environment variable,
# uncomment and paste your Claude API key below:
# ANTHROPIC_API_KEY = "paste-your-claude-key-here"
# ===================================================================

if not OPENAI_API_KEY and not ANTHROPIC_API_KEY:
    st.error("⚠️ No API key found. Please set OPENAI_API_KEY or ANTHROPIC_API_KEY environment variable.")
    st.stop()

#Upload PDF files
st.header("RAG Chatbot")

with  st.sidebar:
    st.title("Your Documents")
    file = st.file_uploader(" Upload a PDf file and start asking questions", type="pdf")

#Extract the text
if file is not None:
    pdf_reader = PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
        #st.write("Extract the text ==>"+text)

#Break it into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        separators="\n",
        chunk_size=1000,
        chunk_overlap=150,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    #st.write("Break it into chunks => " + str(chunks))

    # generating embedding
    try:
        embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)

        # creating vector store - FAISS
        vector_store = FAISS.from_texts(chunks, embeddings)
    except OpenAIError as e:
        st.error("OpenAI API error while creating embeddings: {}".format(str(e)))
        st.stop()

    # get user question
    user_question = st.text_input("Type Your question here")

    # do similarity search
    if user_question:
        match = vector_store.similarity_search(user_question)
        st.write(match)

        # define the LLM
        if ANTHROPIC_API_KEY:
            llm = ChatAnthropic(
                api_key=ANTHROPIC_API_KEY,
                temperature=0,
                max_tokens=1000,
                model_name="claude-3-5-sonnet-20241022"
            )
        else:
            llm = ChatOpenAI(
                openai_api_key=OPENAI_API_KEY,
                temperature=0, #specific and non-random
                max_tokens=1000,
                model_name="gpt-3.5-turbo"
            )

        # output results
        # chain -> take the question, get relevant document, pass it to the LLM, generate the output
        prompt_template = PromptTemplate(
            input_variables=["context", "question"],
            template="""Use the following context to answer the question. If you can't find the answer in the context, say so.
            
Context: {context}

Question: {question}

Answer:"""
        )
        
        # Combine matched documents into context
        context = "\n\n".join([doc.page_content for doc in match])

        # Create and run the chain
        chain = (
            RunnablePassthrough.assign(context=lambda _: context)
            | prompt_template
            | llm
            | StrOutputParser()
        )

        try:
            response = chain.invoke({"question": user_question})
            st.write(response)
        except RateLimitError as e:
            st.error("OpenAI rate limit / quota exceeded: {}".format(str(e)))
        except OpenAIError as e:
            st.error("OpenAI API error: {}".format(str(e)))
        except Exception as e:
            st.error("Unexpected error while querying the model: {}".format(str(e)))


#who can be president of India? format in bullet points
#Can you summarize the process of election of the president of India?
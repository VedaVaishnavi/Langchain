# ==============================
# COMPLETE RAG PIPELINE (NOVA FIXED)
# ==============================

import os
import boto3
import pandas as pd
from dotenv import load_dotenv

# LangChain
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.memory import ConversationBufferWindowMemory
from langchain.schema import Document

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Pinecone as LC_Pinecone
from langchain_aws import BedrockEmbeddings

# Nova LLM
from langchain_aws import ChatBedrockConverse
from langchain_core.messages import HumanMessage

# Pinecone
from pinecone import Pinecone, ServerlessSpec

# ==============================
# LOAD ENV
# ==============================

load_dotenv()

AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET = os.getenv("S3_BUCKET_NAME")
S3_KEY = os.getenv("S3_FILE_KEY")

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")

LLM_MODEL = os.getenv("BEDROCK_LLM_MODEL_ID")
EMBED_MODEL = os.getenv("BEDROCK_EMBEDDING_MODEL_ID")

TOP_K = int(os.getenv("TOP_K", 3))
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 200))

# ==============================
# INIT CLIENTS
# ==============================

s3 = boto3.client("s3", region_name=AWS_REGION)

pc = Pinecone(api_key=PINECONE_API_KEY)

# ==============================
# CREATE INDEX
# ==============================

if INDEX_NAME not in pc.list_indexes().names():
    pc.create_index(
        name=INDEX_NAME,
        dimension=1024,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

index = pc.Index(INDEX_NAME)

# ==============================
# INIT MODELS
# ==============================

embeddings = BedrockEmbeddings(model_id=EMBED_MODEL)

llm = ChatBedrockConverse(
    model=LLM_MODEL,
    region_name=AWS_REGION
)

memory = ConversationBufferWindowMemory(
    k=5,
    memory_key="chat_history",
    return_messages=True
)

# ==============================
# LOAD FILE FROM S3
# ==============================

print("📥 Loading file from S3...")

response = s3.get_object(Bucket=S3_BUCKET, Key=S3_KEY)
file_content = response["Body"].read()

file_extension = S3_KEY.split(".")[-1].lower()
documents = []

# ==============================
# PDF
# ==============================

if file_extension == "pdf":
    with open("temp.pdf", "wb") as f:
        f.write(file_content)

    loader = PyPDFLoader("temp.pdf")
    documents = loader.load()

# ==============================
# XLSX
# ==============================

elif file_extension in ["xlsx", "xls"]:
    with open("temp.xlsx", "wb") as f:
        f.write(file_content)

    df = pd.read_excel("temp.xlsx")

    for _, row in df.iterrows():
        row_text = " | ".join([f"{col}: {row[col]}" for col in df.columns])
        documents.append(Document(page_content=row_text))

else:
    raise ValueError("Unsupported file type")

# ==============================
# SPLIT
# ==============================

print("📄 Splitting documents...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)

chunks = splitter.split_documents(documents)

# ==============================
# VECTORSTORE
# ==============================

os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY

print("🧠 Connecting to Pinecone...")

vectorstore = LC_Pinecone.from_existing_index(
    index_name=INDEX_NAME,
    embedding=embeddings
)

print("✅ Vectorstore ready!")

# ==============================
# PROMPT
# ==============================

def build_prompt(context, query, chat_history):
    history_text = ""

    for msg in chat_history:
        role = "User" if msg.type == "human" else "Assistant"
        history_text += f"{role}: {msg.content}\n"

    return f"""
You are a helpful assistant.

Chat History:
{history_text}

Context:
{context}

Question:
{query}
"""

# ==============================
# QUERY
# ==============================

def ask_question(query):
    docs = vectorstore.similarity_search(query, k=TOP_K)
    context = "\n".join([doc.page_content for doc in docs])

    chat_history = memory.load_memory_variables({})["chat_history"]

    prompt = build_prompt(context, query, chat_history)

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    answer = response.content

    memory.save_context(
        {"input": query},
        {"output": answer}
    )

    return answer

# ==============================
# CHAT LOOP
# ==============================

print("\n🤖 RAG Chatbot Ready! Type 'exit' to quit.\n")
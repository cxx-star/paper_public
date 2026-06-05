from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_chroma import Chroma
from src.config import (
    EMBEDDING_MODEL, LLM_MODEL, LLM_API_KEY, LLM_BASE_URL, PERSIST_DIR
)


def get_embedding():
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


def get_llm():
    return ChatOpenAI(
        model=LLM_MODEL,#type:ignore
        api_key=LLM_API_KEY,#type:ignore
        base_url=LLM_BASE_URL,
    )


def get_vectorstore(embedding=None):
    if embedding is None:
        embedding = get_embedding()
    return Chroma(persist_directory=PERSIST_DIR, embedding_function=embedding)

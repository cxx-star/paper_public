import os
import glob
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from src.config import CHUNK_SIZE, CHUNK_OVERLAP, PDF_DIR, PERSIST_DIR
from src.models import get_embedding


def load_documents(pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    return loader.load()


def load_all_documents(pdf_dir: str = PDF_DIR):
    all_docs = []
    pdf_files = glob.glob(os.path.join(pdf_dir, "*.pdf"))
    for pdf_path in pdf_files:
        docs = load_documents(pdf_path)
        all_docs.extend(docs)
        print(f"已加载: {os.path.basename(pdf_path)} ({len(docs)}页)")
    return all_docs


def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    )
    return splitter.split_documents(docs)


def ingest(pdf_dir: str = PDF_DIR):
    docs = load_all_documents(pdf_dir)
    chunks = split_documents(docs)
    print(f"共加载 {len(docs)} 页，切分为 {len(chunks)} 块")

    embedding = get_embedding()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding,
        persist_directory=PERSIST_DIR,
    )
    print(f"已存入 {vectorstore._collection.count()} 条向量")
    return vectorstore


if __name__ == "__main__":
    ingest()

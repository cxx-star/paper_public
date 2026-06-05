import os
from dotenv import load_dotenv

load_dotenv()

# LLM
LLM_MODEL = os.getenv("MODEL_NAME")
LLM_API_KEY = os.getenv("OPENAI_API_KEY")
LLM_BASE_URL = os.getenv("OPENAI_API_BASE")

# Embedding
# EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
EMBEDDING_MODEL = "model_paraphrase-multilingual-MiniLM-L12-v2"

# 文档处理
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
PDF_DIR = "data"

# 向量库
PERSIST_DIR = "data/vectorstore"
SEARCH_K = 5

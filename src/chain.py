from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from src.config import SEARCH_K
from src.models import get_embedding, get_llm, get_vectorstore
import os

PROMPT_TEMPLATE = """根据以下上下文回答问题。如果上下文中没有相关信息，请说明无法回答。

上下文：
{context}

问题：{question}"""


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def build_chain():
    embedding = get_embedding()
    vectorstore = get_vectorstore(embedding)
    retriever = vectorstore.as_retriever(search_kwargs={"k": SEARCH_K})
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain
def query_with_sources(question: str):
    # 第一步：检索相关文档
    embedding = get_embedding()
    vectorstore = get_vectorstore(embedding)
    retriever = vectorstore.as_retriever(search_kwargs={"k": SEARCH_K})
    docs = retriever.invoke(question)

    # 第二步：把 docs 喂给 LLM 生成回答
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    context = "\n\n".join(doc.page_content for doc in docs)
    answer = (prompt | llm | StrOutputParser()).invoke(
        {"context": context, "question": question}
    )

      # 第三步：提取来源信息
    sources = []
    for doc in docs:
        page = doc.metadata.get("page", 0)
        source = doc.metadata.get("source", "未知文档")
        # 只取文件名，不要完整路径
        filename = os.path.basename(source)
        sources.append({"file": filename, "page": page + 1})
    # 去重
    sources = list({(s["file"], s["page"]): s for s in sources}.values())
    return answer, sources

if __name__ == "__main__":
    chain = build_chain()
    answer = chain.invoke("相场法的基本原理是什么？")
    print(answer)

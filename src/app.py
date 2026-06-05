import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
from src.chain import query_with_sources

st.set_page_config(page_title="论文问答系统", page_icon="📄")
st.title("📄 论文问答系统")
st.caption("基于 RAG 的学术论文智能问答")


# @st.cache_resource
# def load_chain():
#     return build_chain()


# chain = load_chain()

question = st.text_input("输入你的问题：", placeholder="例如：相场法的基本原理是什么？")
answer, sources = query_with_sources(question)
st.write(answer)
st.markdown("**📖 参考来源：**")
# st.caption(f"📖 参考来源：第 {', '.join(str(p+1) for p in sources)} 页")
for s in sources:
    st.caption(f"- {s['file']} 第 {s['page']} 页")
# if question:
#     with st.spinner("正在检索并生成回答..."):
#         answer = chain.invoke(question)
#     st.markdown("### 回答")
#     st.write(answer)

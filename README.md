# 论文问答系统

项目介绍：基于提供的论文内容解答相关问题，帮助研究生解决科研难题。

## 效果预览

![效果截图](img\image2.png)

## 架构图

```mermaid
graph 
    first(论文准备) --> |PyPDFLoader| blk1[论文载入]
    blk1 --> blk2[论文切块]
    blk2 --> blk3[向量存储]
    model1(Embedding) -->blk3
    blk3 --> blk4[提问]
    blk4 --> blk5[上下文检索]
    blk5 --> blk6[生成模板]
    blk6 --> |LLM|result(获得回答)
    linkStyle default stroke:#ffaa00
```

## 技术栈

- **langchain**: RAG链编排
- **HuggingFace**: 本地Embedding模型
- **ChromaDB**: 向量数据库
- **Streamlit**: Web UI

## Quick Start

1.安装依赖

```cmd
pip install -r requirements.txt
```

2.在data文件夹中放入参考论文

3.运行ingest.py，将论文分块并向量化存储于vectorstore文件夹中。

```cmd
python -m src.ingest
```

4.运行app.py，在可视化界面下进行问答。

```cmd
streamlit run src/app.py
```

## 项目结构说明

```text
my_rag/
├── data/                # 存放原始论文 PDF 文件
│   ├──vectorstore       # 存放向量化Chunk，自动生成
│   └──论文.pdf    
├── src/                 # 核心源代码目录
│   ├── __init__.py      # 使 src 成为一个 Python 包
│   ├── ingest.py        # 数据处理与向量入库脚本
│   ├── chain.py         # 封装 LangChain 的 RAG 核心链逻辑
│   ├── models.py        # 定义 Embedding 和 LLM 模型配置
│   ├── config.py        # 记录关键参数，模型配置
│   └── app.py           # 实现可视化
├── .env                 # 环境变量配置文件（API Keys 等）
└── requirements.txt     # 项目依赖库列表
```

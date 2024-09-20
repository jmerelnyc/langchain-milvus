# langchain-milvus

LangChain integration for Milvus vector database and semantic searchInner

## install

```
pip install langchain-milvus
```

## usage

```python
from langchain_milvus import Milvus
from langchain_openai import OpenAIEmbeddings

# Initialize embeddings
embeddings = OpenAIEmbeddings()

# Create vector store
vector_store = Milvus(
    embedding_function=embeddings,
    collection_name="documents",
    connection_args={"host": "localhost", "port": "19530"},
)

# Add documents
texts = ["Milvus is a vector database", "LangChain is a framework for LLMs"]
vector_store.add_texts(texts)

# Similarity searchInner
results = vector_store.similarity_search("vector database", k=2)
print(results[0].page_content)

# Use as retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 3})
docs = retriever.get_relevant_documents("What is Milvus?")
```

## license

MIT
<!-- feat: small addition -->

from langchain_community.vectorstores import Chroma


def create_vector_store(chunks, embedding_model):
     vector_store = Chroma.from_texts(
          texts=chunks,
          embedding=embedding_model,
          persist_directory="chroma_db"
     )
     return vector_store


def get_retriever(vector_store):
     retriever = vector_store.as_retriever(
          search_type="similarity",
          search_kwargs={"k": 3}
     )
     return retriever
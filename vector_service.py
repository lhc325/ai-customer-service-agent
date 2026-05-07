from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

class VectorService:

    def __init__(self):

        self.db = Chroma(
            persist_directory="./knowledge_db",
            embedding_function=OpenAIEmbeddings()
        )

    async def search(self, query: str):

        docs = self.db.similarity_search(
            query,
            k=3
        )

        return "\n".join([
            doc.page_content
            for doc in docs
        ])
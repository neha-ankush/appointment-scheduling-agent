# Placeholder vector store adapter; swap with Chroma/Pinecone/Qdrant in production.
class VectorStore:
    def __init__(self):
        self.store = []
    def add(self, embedding, metadata):
        self.store.append((embedding, metadata))
    def query(self, embedding, top_k=3):
        return sorted(self.store, key=lambda x: -x[0][0])[:top_k]

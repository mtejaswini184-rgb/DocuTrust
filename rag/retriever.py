import faiss
import pickle
import numpy as np

from rag.embeddings import model

INDEX_PATH = "vector_db/doc_index.faiss"
CHUNKS_PATH = "vector_db/chunks.pkl"


def retrieve_chunks(question, top_k=3):
    """
    Retrieve the most relevant chunks and their indices.
    """

    index = faiss.read_index(INDEX_PATH)

    with open(CHUNKS_PATH, "rb") as f:
        chunks = pickle.load(f)

    question_embedding = model.encode([question])
    question_embedding = np.array(question_embedding).astype("float32")

    distances, indices = index.search(question_embedding, top_k)

    results = []

    for idx in indices[0]:
        if 0 <= idx < len(chunks):
            results.append({
                "chunk": chunks[idx],
                "chunk_id": idx
            })

    return results
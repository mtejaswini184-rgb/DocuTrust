import faiss
import numpy as np
import pickle
import os

VECTOR_DB_FOLDER = "vector_db"

os.makedirs(VECTOR_DB_FOLDER, exist_ok=True)


def save_to_faiss(chunks, embeddings):
    """
    Save embeddings and chunks to FAISS.
    """

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    faiss.write_index(index, os.path.join(VECTOR_DB_FOLDER, "doc_index.faiss"))

    with open(os.path.join(VECTOR_DB_FOLDER, "chunks.pkl"), "wb") as f:
        pickle.dump(chunks, f)

    return len(chunks)
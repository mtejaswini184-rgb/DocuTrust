from rag.pdf_loader import extract_text
from rag.text_splitter import split_text
from rag.embeddings import create_embeddings
from rag.vector_store import save_to_faiss
from rag.retriever import retrieve_chunks
from rag.llm import ask_llm


def process_pdf(pdf_path):
    """
    Complete PDF processing pipeline.

    Steps:
    1. Extract text from PDF
    2. Split text into chunks
    3. Generate embeddings
    4. Store embeddings in FAISS
    """

    # Extract text
    text = extract_text(pdf_path)

    if not text.strip():
        raise ValueError("No readable text found in the uploaded PDF.")

    # Split text
    chunks = split_text(text)

    if len(chunks) == 0:
        raise ValueError("Failed to generate text chunks.")

    # Generate embeddings
    embeddings = create_embeddings(chunks)

    # Save to FAISS
    save_to_faiss(chunks, embeddings)

    return {
        "status": "success",
        "chunks_processed": len(chunks)
    }


def answer_question(question):
    """
    Complete RAG Question Answering Pipeline.

    Steps:
    1. Retrieve relevant chunks
    2. Build context
    3. Ask Ollama
    4. Return answer with source citations
    """

    # Retrieve relevant chunks
    retrieved = retrieve_chunks(question)

    if len(retrieved) == 0:
        return {
            "answer": "I couldn't find any relevant information in the uploaded document.",
            "sources": []
        }

    # Build context
    context = "\n\n".join(
        item["chunk"] for item in retrieved
    )

    # Ask LLM
    answer = ask_llm(question, context)

    # Prepare citations
    sources = []

    for item in retrieved:
        sources.append(f"Chunk {item['chunk_id'] + 1}")

    return {
        "answer": answer,
        "sources": sources
    }
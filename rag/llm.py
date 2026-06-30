import ollama


def ask_llm(question, context):
    """
    Generate an answer using Ollama based only on the retrieved context.
    """

    prompt = f"""
You are DocTrust, an AI assistant that answers questions ONLY using the provided document context.

Instructions:
1. Answer ONLY from the provided context.
2. If the answer is not present in the context, reply exactly:
   "I couldn't find that information in the uploaded document."
3. Be clear and concise.
4. Format your response professionally.
5. If the answer contains a list (skills, programming languages, tools, certifications, education, experience, projects, etc.), display each item as a bullet point.
6. If the user asks for a summary, write it in short paragraphs.
7. Do not invent or assume information.

-----------------------------
Context:
{context}
-----------------------------

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
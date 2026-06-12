from utils.llm import ask_llm


def generate_answer(query, results):

    if not results:
        return "No relevant information found."

    context = ""

    for result in results:

        context += result["content"]
        context += "\n\n"

    prompt = f"""
You are a document intelligence assistant.

Answer the user's question using ONLY the provided context.

Question:
{query}

Context:
{context}

Provide:
1. A concise answer.
2. Key points if relevant.
3. Do not invent information.
"""

    answer = ask_llm(prompt)

    return answer
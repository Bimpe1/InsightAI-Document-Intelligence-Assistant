def generate_answer(query, results):

    if not results:
        return "No relevant information found."

    answer = ""

    answer += f"Question: {query}\n\n"

    answer += "Based on the uploaded document(s), here is the most relevant information:\n\n"

    for result in results:

        answer += result["content"] + "\n\n"

    return answer
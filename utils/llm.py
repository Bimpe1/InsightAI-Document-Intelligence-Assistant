import requests


def ask_llm(prompt):

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen2.5:1.5b",
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.2,
                    "num_predict": 150
                }
            },
            timeout=120
        )

        return response.json()["response"]

    except Exception as e:

        return f"LLM Error: {str(e)}"
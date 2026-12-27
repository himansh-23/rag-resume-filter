#it build prompts using retrieved context

def build_prompt(question :str, chunks: list) -> str:
    context = ""

    for result in chunks:
        text = result["text"]
        context += text + "\n\n"

    prompt = f"""
            You are a question-answering assistant.

            Answer the question using ONLY the provided context.

            Rules:
            1. Do not invent information.
            2. If the answer is not present in the context, say:
            "I could not find this information in the document."
            3. Keep your answer concise.
            4. Do not use external knowledge.

            CONTEXT:
            {context}

            QUESTION:
            {question}

            ANSWER:
            """
    return prompt
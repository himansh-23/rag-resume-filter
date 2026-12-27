from ollama import Client


class LLM:

    def __init__(self, model="qwen-local:latest"):
        self.model = model
        self.client = Client(host="http://localhost:11434")

    def generate(self, prompt: str) -> str:

        response = self.client.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0.1
            }
        )

        return response["message"]["content"]
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


class GeminiLLM:
    def __init__(self, model: str = "gemini-2.5-flash"):
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env file")

        self.llm = ChatGoogleGenerativeAI(
            model=model, temperature=0.2, google_api_key=api_key
        )

    def generate(self, query: str, context: str) -> str:
        prompt = f"""
You are a financial analyst.

Answer ONLY using the provided context.
If the answer is not present, say "Not found in document".

Context:
{context}

Question:
{query}

Answer:
"""
        response = self.llm.invoke(prompt)
        return response.content

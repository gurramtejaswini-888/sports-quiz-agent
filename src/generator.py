from google import genai
from src.config import GEMINI_API_KEY


class QuizGenerator:
    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate_quiz(self, context, topic):
        prompt = f"""
You are an expert sports quiz generator.

Generate EXACTLY 5 multiple-choice questions.

IMPORTANT:
- Use ONLY information related to {topic}.
- Ignore information about any other sports.
- Questions should be based only on the provided context.
- Each question must have exactly 4 options (A, B, C, D).
- Mention the correct answer after each question.
- Keep the questions clear, concise, and easy to understand.

Topic:
{topic}

Context:
{context}
"""

        response = self.client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt
        )

        return response.text
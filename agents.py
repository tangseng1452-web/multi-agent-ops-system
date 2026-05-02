
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

MODEL = os.getenv("MODEL", "gpt-4o-mini")


class BaseAgent:
    def __init__(self, role):
        self.role = role

    def run(self, prompt):
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": f"You are a professional {self.role}."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        return response.choices[0].message.content


class PlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__("Task Planning Agent")


class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__("Research Agent")


class ContentAgent(BaseAgent):
    def __init__(self):
        super().__init__("Content Generation Agent")


class ReviewAgent(BaseAgent):
    def __init__(self):
        super().__init__("Quality Review Agent")

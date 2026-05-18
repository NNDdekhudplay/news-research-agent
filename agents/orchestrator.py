from openai import OpenAI
import json


class OrchestratorAgent:
    def __init__(self, client: OpenAI):
        self.client = client
        self.name = "OrchestratorAgent"

    def generate_queries(self, topic: str) -> list[str]:
        response = self.client.chat.completions.create(
            model="openai/gpt-4o-mini",
            temperature=0.3,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a research coordinator. Given a topic, generate exactly 3 "
                        "focused and distinct search queries to gather comprehensive news coverage. "
                        "Return a JSON array of 3 strings and nothing else."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Topic: {topic}",
                },
            ],
        )

        raw = response.choices[0].message.content.strip()
        # Strip markdown code fences if model wraps output despite instructions
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
            raw = raw.strip()
        queries = json.loads(raw)
        return queries[:3]

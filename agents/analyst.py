from openai import OpenAI
import json


class AnalystAgent:
    def __init__(self, client: OpenAI):
        self.client = client
        self.name = "AnalystAgent"

    def analyze(self, raw_results: list[dict]) -> dict:
        if not raw_results:
            return {
                "key_facts": [],
                "trends": [],
                "names_and_events": [],
                "sentiment": "neutral",
                "note": "No search results were available to analyze.",
            }

        articles_text = "\n\n".join(
            f"[{i+1}] {r['title']}\nSource: {r['source']} | Date: {r['date']}\n{r['body']}"
            for i, r in enumerate(raw_results)
        )

        response = self.client.chat.completions.create(
            model="openai/gpt-4o-mini",
            temperature=0.3,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a news analyst. Analyze the provided articles and extract structured insights. "
                        "Return a JSON object with exactly these keys:\n"
                        "- key_facts: array of 5-8 specific factual findings\n"
                        "- trends: array of 3-5 patterns or emerging directions\n"
                        "- names_and_events: array of important people, organizations, or events mentioned\n"
                        "- sentiment: one of 'positive', 'negative', 'neutral', or 'mixed'\n"
                        "Return only the JSON object, no markdown."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Analyze these news articles:\n\n{articles_text}",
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
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {
                "key_facts": [],
                "trends": [],
                "names_and_events": [],
                "sentiment": "neutral",
                "note": "Analysis could not be parsed. Raw model output was malformed.",
            }

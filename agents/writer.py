from openai import OpenAI


class WriterAgent:
    def __init__(self, client: OpenAI):
        self.client = client
        self.name = "WriterAgent"

    def write_report(self, topic: str, analysis: dict) -> str:
        analysis_text = (
            f"Key Facts:\n" + "\n".join(f"- {f}" for f in analysis.get("key_facts", [])) +
            f"\n\nTrends:\n" + "\n".join(f"- {t}" for t in analysis.get("trends", [])) +
            f"\n\nImportant Names & Events:\n" + "\n".join(f"- {n}" for n in analysis.get("names_and_events", [])) +
            f"\n\nOverall Sentiment: {analysis.get('sentiment', 'neutral')}"
        )

        if analysis.get("note"):
            analysis_text += f"\n\nNote: {analysis['note']}"

        response = self.client.chat.completions.create(
            model="openai/gpt-4o-mini",
            temperature=0.3,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional research writer. Write a structured news research report "
                        "of 400-500 words based on the provided analysis. "
                        "Use these exact section headers:\n"
                        "## Summary\n## Key Findings\n## Trends\n## Conclusion\n\n"
                        "Write in clear, professional English. No bullet points in Summary or Conclusion. "
                        "Use bullet points only in Key Findings and Trends."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Topic: {topic}\n\nAnalysis Data:\n{analysis_text}",
                },
            ],
        )

        return response.choices[0].message.content.strip()

from ddgs import DDGS


class ResearcherAgent:
    def __init__(self):
        self.name = "ResearcherAgent"

    def search(self, queries: list[str]) -> list[dict]:
        all_results = []

        for query in queries:
            try:
                results = DDGS().news(query, max_results=5)
                for item in results:
                    all_results.append(
                        {
                            "query": query,
                            "title": item.get("title", ""),
                            "url": item.get("url", ""),
                            "body": item.get("body", ""),
                            "source": item.get("source", ""),
                            "date": item.get("date", ""),
                        }
                    )
            except Exception:
                continue

        return all_results

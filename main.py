import os
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import print as rprint

from agents import OrchestratorAgent, ResearcherAgent, AnalystAgent, WriterAgent

load_dotenv()

console = Console()


def main():
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        console.print("[bold red]Error:[/bold red] OPENROUTER_API_KEY not found in .env file.")
        return

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    orchestrator = OrchestratorAgent(client)
    researcher = ResearcherAgent()
    analyst = AnalystAgent(client)
    writer = WriterAgent(client)

    console.print(Panel.fit(
        "[bold cyan]News Research Agent[/bold cyan]\n[dim]Multi-agent pipeline: Search → Analyze → Report[/dim]",
        border_style="cyan"
    ))
    console.print()

    while True:
        topic = input("Enter a topic to research (or 'q' to quit): ").strip()
        if not topic or topic.lower() == "q":
            break

        console.print()

        console.print("[bold yellow][1/4] OrchestratorAgent[/bold yellow] — Generating search queries...")
        queries = orchestrator.generate_queries(topic)
        for i, q in enumerate(queries, 1):
            console.print(f"  [dim]Query {i}:[/dim] {q}")
        console.print()

        console.print("[bold blue][2/4] ResearcherAgent[/bold blue] — Searching news...")
        raw_results = researcher.search(queries)
        if raw_results:
            console.print(f"  Found [bold]{len(raw_results)}[/bold] articles across {len(queries)} queries.")
        else:
            console.print("  [yellow]Warning:[/yellow] No results returned. Proceeding with empty dataset.")
        console.print()

        console.print("[bold magenta][3/4] AnalystAgent[/bold magenta] — Analyzing with gpt-4o-mini...")
        analysis = analyst.analyze(raw_results)
        console.print(f"  Sentiment detected: [bold]{analysis.get('sentiment', 'N/A')}[/bold]")
        console.print(f"  Key facts extracted: [bold]{len(analysis.get('key_facts', []))}[/bold]")
        console.print(f"  Trends identified: [bold]{len(analysis.get('trends', []))}[/bold]")
        console.print()

        console.print("[bold green][4/4] WriterAgent[/bold green] — Writing report with gpt-4o-mini...")
        report = writer.write_report(topic, analysis)
        console.print()

        console.print(Panel(
            Text(report),
            title=f"[bold white]News Research Report: {topic}[/bold white]",
            border_style="green",
            padding=(1, 2),
        ))
        console.print()
        console.print("[dim]Pipeline complete.[/dim]")
        console.print()


if __name__ == "__main__":
    main()

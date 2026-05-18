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

    topic = input("Enter a topic to research: ").strip()
    if not topic:
        console.print("[bold red]No topic entered. Exiting.[/bold red]")
        return

    console.print()

    # --- Step 1: OrchestratorAgent generates search queries ---
    console.print("[bold yellow][1/4] OrchestratorAgent[/bold yellow] — Generating search queries...")
    queries = orchestrator.generate_queries(topic)
    for i, q in enumerate(queries, 1):
        console.print(f"  [dim]Query {i}:[/dim] {q}")
    console.print()

    # --- Step 2: ResearcherAgent searches DuckDuckGo ---
    console.print("[bold blue][2/4] ResearcherAgent[/bold blue] — Searching news...")
    raw_results = researcher.search(queries)

    if raw_results:
        console.print(f"  Found [bold]{len(raw_results)}[/bold] articles across {len(queries)} queries.")
    else:
        console.print("  [yellow]Warning:[/yellow] No results returned. Proceeding with empty dataset.")
    console.print()

    # --- Step 3: AnalystAgent extracts insights ---
    console.print("[bold magenta][3/4] AnalystAgent[/bold magenta] — Analyzing with gpt-4o-mini...")
    analysis = analyst.analyze(raw_results)
    console.print(f"  Sentiment detected: [bold]{analysis.get('sentiment', 'N/A')}[/bold]")
    console.print(f"  Key facts extracted: [bold]{len(analysis.get('key_facts', []))}[/bold]")
    console.print(f"  Trends identified: [bold]{len(analysis.get('trends', []))}[/bold]")
    console.print()

    # --- Step 4: WriterAgent produces the final report ---
    console.print("[bold green][4/4] WriterAgent[/bold green] — Writing report with gpt-4o-mini...")
    report = writer.write_report(topic, analysis)
    console.print()

    # --- Display final report ---
    report_panel = Panel(
        Text(report),
        title=f"[bold white]News Research Report: {topic}[/bold white]",
        border_style="green",
        padding=(1, 2),
    )
    console.print(report_panel)
    console.print()
    console.print("[dim]Pipeline complete.[/dim]")


if __name__ == "__main__":
    main()

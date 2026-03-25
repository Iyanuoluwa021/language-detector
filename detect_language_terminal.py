import requests
from rich.console import Console
from rich.table import Table

API_URL = "http://127.0.0.1:5000/api/detect"

console = Console()

def detect_language(text):
    try:
        response = requests.post(API_URL, json={"text": text})
        response.raise_for_status()
        data = response.json()
        results = data.get("results", [])

        if not results:
            console.print("[bold red]No languages detected.[/bold red]")
            return

        table = Table(title="🌐 Top Detected Languages")
        table.add_column("Language", justify="center")
        table.add_column("Code", justify="center")
        table.add_column("Confidence", justify="center")
        table.add_column("Flag", justify="center")

        for lang in results:
            table.add_row(
                lang["language_name"],
                lang["language_code"],
                f"{lang['confidence']}%",
                lang.get("flag", "")
            )

        console.print(table)

    except requests.exceptions.RequestException as e:
        console.print(f"[bold red]Error calling API:[/bold red] {e}")

if __name__ == "__main__":
    text = input("Enter text to detect language: ")
    detect_language(text)
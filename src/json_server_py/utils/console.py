from rich.console import Console

console = Console()
error_console = Console(stderr=True)


def print_startup_message(*, db_path: str, host: str, port: int, resources: list[str]) -> None:
    console.print("[bold green]json-server-py is running[/bold green]")
    console.print(f"DB: {db_path}")
    console.print(f"URL: http://{host}:{port}")
    console.print(f"Resources: {', '.join(resources)}")


def print_error(message: str) -> None:
    error_console.print(f"[bold red]Error:[/bold red] {message}")

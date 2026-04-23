import os
import sys
from dotenv import load_dotenv

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt

from agent.tutor import DSATutor
from utils.logger import setup_logger

# Load environment variables from .env if present
load_dotenv()

logger = setup_logger(__name__)

def main():
    console = Console()
    
    console.print(Panel.fit(
        "[bold green]Welcome to the Socratic DSA Tutor![/bold green]\n"
        "I am here to help you master Data Structures and Algorithms.\n"
        "I won't give you the answers directly; instead, we'll work through problems together.\n"
        "Type [bold red]'exit'[/bold red] or [bold red]'quit'[/bold red] to end the session.",
        title="DSA Tutor",
        border_style="green"
    ))

    # Initialize the tutor
    with console.status("[bold cyan]Initializing AI Tutor...", spinner="dots"):
        model_name = os.environ.get("LLM_MODEL", "gpt-4o-mini")
        tutor = DSATutor(model_name=model_name)
    
    if not os.environ.get("OPENAI_API_KEY") or os.environ.get("OPENAI_API_KEY") == "your-openai-api-key-here":
        console.print("[bold red]Warning: OPENAI_API_KEY is not set or is using the default placeholder.[/bold red]")
        console.print("Please update your .env file with a valid OpenAI API key to get actual responses.")

    # Main Chat Loop
    while True:
        try:
            # We use rich's Prompt for a nice input interface
            user_input = Prompt.ask("\n[bold blue]You[/bold blue]")
            
            if user_input.lower() in ['exit', 'quit']:
                console.print("[bold green]Goodbye! Keep practicing those algorithms![/bold green]")
                break
                
            if not user_input.strip():
                continue

            with console.status("[bold magenta]Tutor is thinking...", spinner="dots"):
                response = tutor.process_input(user_input)
            
            # Print response beautifully parsed as Markdown
            console.print("\n[bold magenta]DSA Tutor:[/bold magenta]")
            console.print(Markdown(response))
            
        except KeyboardInterrupt:
            console.print("\n[bold green]Goodbye! Keep practicing those algorithms![/bold green]")
            break
        except Exception as e:
            logger.error(f"Unexpected error in main loop: {e}", exc_info=True)
            console.print(f"[bold red]An unexpected error occurred: {e}[/bold red]")

if __name__ == "__main__":
    main()

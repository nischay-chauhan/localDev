#!/usr/bin/env python3
"""
LocalDev: The Autonomous Software House

A local, free version of "Devin" - the AI software engineer.
Give it a prompt like "Create a Snake game in Python" and it will:
- Plan the file structure
- Generate code for each file
- Review and fix errors
- Write files to disk

Powered by Ollama (local LLM) and LangGraph (orchestration).
"""

from graph import app, visualize_graph
from state import create_initial_state


def print_banner() -> None:
    """Display the application banner."""
    print("\n" + "=" * 60)
    print(" LocalDev: The Autonomous Software House")
    print("=" * 60)
    print("Give me a task and I'll build it for you!")
    print("All files will be saved to the 'output/' directory.\n")


def print_result(result: dict) -> None:
    """Display the execution results."""
    print("\n" + "-" * 60)
    print("Execution Complete!")
    print("-" * 60)
    
    if result.get("file_plan"):
        print(f"\n Planned files: {result['file_plan']}")
    
    if result.get("completed_files"):
        print(f" Completed files: {result['completed_files']}")
        print("\n Check the 'output/' folder for your files!")
    else:
        print("\n No files were generated yet.")
    
    if result.get("error_count", 0) > 0:
        print(f"\n Encountered {result['error_count']} error(s) during generation")


def main() -> None:
    """Main entrypoint for LocalDev."""
    print_banner()
    
    task = input("Enter your task (e.g., 'Create a Snake game in Python'): ").strip()
    
    if not task:
        print("No task provided. Exiting.")
        return
    
    print(f"\n🚀 Starting work on: {task}\n")
    
    initial_state = create_initial_state(task)
    
    try:
        result = app.invoke(initial_state)
        print_result(result)
    except Exception as e:
        print(f"\n Error during execution: {e}")
        raise

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
LocalDev: The Autonomous Software House

A local AI software engineer that creates projects from natural language prompts.
"""

from graph import app
from state import create_initial_state


def print_banner() -> None:
    print("\n" + "=" * 60)
    print("LocalDev: The Autonomous Software House")
    print("=" * 60)
    print("Give me a task and I'll build it for you!")
    print("All files will be saved to the 'output/' directory.\n")


def print_result(result: dict) -> None:
    print("\n" + "-" * 60)
    print("Execution Complete!")
    print("-" * 60)
    
    if result.get("file_plan"):
        print(f"\nPlanned files: {result['file_plan']}")
    
    if result.get("completed_files"):
        print(f"Completed files: {result['completed_files']}")
        print("\nCheck the 'output/' folder for your files!")
    else:
        print("\nNo files were generated yet.")
    
    if result.get("error_count", 0) > 0:
        print(f"\nEncountered {result['error_count']} error(s) during generation")


def main() -> None:
    print_banner()
    
    task = input("Enter your task (e.g., 'Create a Snake game in Python'): ").strip()
    
    if not task:
        print("No task provided. Exiting.")
        return
    
    print(f"\nStarting work on: {task}\n")
    
    initial_state = create_initial_state(task)
    
    try:
        result = app.invoke(initial_state)
        print_result(result)
    except Exception as e:
        print(f"\nError during execution: {e}")
        raise


if __name__ == "__main__":
    main()

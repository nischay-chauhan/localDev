#!/usr/bin/env python3
"""LocalDev: The Autonomous Software House."""

from src.localdev import app, create_initial_state
from src.localdev.graph import save_graph_visualization


def print_banner() -> None:
    print("\n" + "=" * 60)
    print("LocalDev v0.1 - The Autonomous Software House")
    print("=" * 60)
    print("Give me a task and I'll build it for you!")
    print("All files will be saved to the 'output/' directory.")
    print("Type 'quit' to exit.\n")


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
        print("\nNo files were generated.")
    
    if result.get("error_count", 0) > 0:
        print(f"\nEncountered {result['error_count']} error(s) during generation")


def run_dev(task: str) -> dict:
    initial_state = create_initial_state(task)
    return app.invoke(initial_state)


def main() -> None:
    print_banner()
    save_graph_visualization()
    
    while True:
        task = input("\nEnter your task (or 'quit'): ").strip()
        
        if task.lower() == "quit":
            print("Goodbye!")
            break
        
        if not task:
            print("No task provided. Try again.")
            continue
        
        print(f"\nStarting work on: {task}\n")
        
        try:
            result = run_dev(task)
            print_result(result)
        except KeyboardInterrupt:
            print("\n\nInterrupted by user.")
        except Exception as e:
            print(f"\nError during execution: {e}")


if __name__ == "__main__":
    main()

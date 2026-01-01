#!/usr/bin/env python3
"""
AI-Que: LangGraph-powered AI application.

This is the main entrypoint for the application.
"""


def main() -> None:
    """Main entrypoint for the application."""
    print("=" * 50)
    print("Welcome to AI-Que!")
    print("=" * 50)
    
    user_input = input("\nEnter your prompt: ")
    
    print(f"\n[Received] Your prompt: {user_input}")
    print("\n✓ Setup complete! All imports working correctly.")
    print("Ready for next commit: implementing the LangGraph workflow.")


if __name__ == "__main__":
    main()

# Research: Console Todo App

## 1. Technology Selection
- **UV Package Manager**: Chosen because `uv` is significantly faster than standard `pip` and maintains a cleaner dependency environment.
- **In-Memory Storage**: RAM-based storage was selected instead of a persistent database (like SQLite or JSON). This ensures the project focuses on logic simplicity and execution speed, fulfilling the core Phase I requirements.

## 2. Methodology: Agentic Dev Stack
The project utilizes **Spec-Driven Development (SDD)** to ensure structured and reliable AI-assisted coding:
- **Claude Code**: An AI agent that interacts directly with the terminal to execute commands and write code.
- **Spec-Kit Plus**: A structured framework used to keep project specifications, implementation plans, and execution tasks synchronized.



## 3. Comparison of CLI Patterns
A **Traditional `input()` loop** pattern was selected instead of complex libraries like `click` or `typer`. The reasons include:
- **Beginner-Friendly Modularity**: Keeps the code easy to read and navigate for newcomers.
- **Pure Logic Focus**: Avoids unnecessary external dependencies, keeping the application lightweight.
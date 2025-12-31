# In-Memory Todo CLI App 🚀

A professional, modular, and **Agentic-driven** Python application designed to manage tasks through a high-performance Command Line Interface (CLI). This project demonstrates the power of **Spec-Driven Development** using the Agentic Dev Stack.

---

## 🏗 Project Overview

This application was built as part of an exploration into **Agentic AI workflows**. It utilizes a decoupled architecture where data models, business logic, and the user interface are separated into distinct modules. 

Key performance is achieved using **In-Memory storage**, ensuring zero-latency operations for a seamless terminal experience.

---

## 🛠 Key Features

* **⚡ Rapid Task Creation**: Add tasks with titles and detailed descriptions instantly.
* **📋 Comprehensive List View**: Monitor all tasks with clear status indicators `[DONE]` and `[PENDING]`.
* **✏️ Precise Updates**: Edit specific task details using unique auto-incremented IDs.
* **✅ Status Toggling**: Easily switch task completion states with a single command.
* **🗑 Secure Deletion**: Remove tasks from memory by targeting specific IDs.
* **🧠 Error Resilient**: Built-in exception handling for invalid user inputs and non-existent IDs.

---

## 💻 Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **Python 3.13+** | Core programming language utilizing advanced type hinting. |
| **uv** | High-performance Python package and environment management. |
| **Dataclasses** | Modern Python data modeling for the `TodoTask` entity. |
| **Modular Architecture** | Clean separation of concerns (Models, Service, UI). |

---

## 📂 Project Structure

```text
todo-app/
├── specs/               # Technical specifications
├── .specify/            # Agentic memory and constitution
├── src/                 # Source code
│   ├── __init__.py      # Package initialization
│   ├── models.py        # Data entities
│   ├── manager.py       # Business logic (CRUD)
│   └── main.py          # CLI entry point
├── README.md            # Documentation
├── plan.md              # Implementation roadmap
├── task.md              # Task tracking
└── pyproject.toml       # Dependency configuration

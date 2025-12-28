<!--
Sync Impact Report:
- Version change: N/A -> 1.0.0
- Modified principles:
    - Stack & Dependencies
    - Code Structure
    - Code Quality
    - Data Storage
    - Agentic Workflow
    - User Interface
- Added sections: Core Principles, Governance
- Removed sections: N/A
- Templates requiring updates:
    - .specify/templates/plan-template.md: ⚠ pending
    - .specify/templates/spec-template.md: ✅ updated
    - .specify/templates/tasks-template.md: ✅ updated
- Follow-up TODOs: None
-->
# Python CLI Todo App Constitution

## Core Principles

### I. Stack & Dependencies
Use Python 3.13+ for application development. `uv` must be used for all dependency management.

### II. Code Structure
All application source code must reside within the `/src` directory. The codebase must maintain a modular structure to ensure maintainability and scalability.

### III. Code Quality
All code must adhere to strict type hinting, clean code principles, and PEP 8 style guidelines. Code must be easily readable and maintainable.

### IV. Data Storage
Data for the application must be stored strictly in-memory. No external databases or persistent file storage mechanisms are permitted at this time.

### V. Agentic Workflow
The Claude agent is required to update `CLAUDE.md` after any changes are made to the project. All development must follow the principles of Spec-Driven Development (SDD).

### VI. User Interface
The primary interface for the application must be a user-friendly Command Line Interface (CLI).

## Governance
This constitution sets the foundational principles for the Python CLI Todo App project. Amendments to this constitution require documentation, clear rationale, and a new version increment. All code contributions and reviews must verify compliance with these principles.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28

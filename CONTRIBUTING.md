# Contributing to CodeMindRAG

First off, thanks for taking the time to contribute! CodeMindRAG is designed to be a universal, scalable RAG system, built primarily to index and query code repositories and technical documentation.

## How to Contribute

### 1. Reporting Bugs
- Ensure the bug was not already reported by searching on GitHub under Issues.
- If you're unable to find an open issue addressing the problem, open a new one. Be sure to include a title and clear description, as much relevant information as possible, and a code sample or an executable test case demonstrating the expected behavior that is not occurring.

### 2. Suggesting Enhancements
- Open a new issue with a clear title and description.
- Explain why this enhancement would be useful to most CodeMindRAG users.

### 3. Pull Requests
- Fork the repository.
- Create a new branch (`git checkout -b feature/amazing-feature`).
- Make your changes.
- Ensure your code follows the existing style, and run the tests (`pytest`).
- Commit your changes (`git commit -m 'Add some amazing feature'`).
- Push to the branch (`git push origin feature/amazing-feature`).
- Open a Pull Request.

## Branching Strategy
- `main` is the production-ready code.
- `develop` contains the latest development changes.
- Feature branches `feature/*` should be merged into `develop`.

## Code Style
Please adhere to standard PEP-8 guidelines for Python code. We use `black` for formatting and `flake8` for linting.

# Codebase Explorer Agent

A tiny tool-using AI agent that explores and understands a code repository.

This project was built as part of an Agentic AI internship task to demonstrate:

- Tool selection using an LLM
- Repository exploration
- Code understanding
- Logging and execution tracking
- Simple agent orchestration

---

## Project Overview

The agent accepts natural language questions about a repository and automatically decides which tool to use.

It can:

1. List all files in a repository
2. Summarize a specific file
3. Answer repository-level questions

Example queries:

- "List all files in this repo"
- "Summarize app.py"
- "Where are API keys stored?"
- "How does this project work?"

---

## Project Structure

```plaintext
codebase-agent/
│
├── agent.py
├── llm.py
├── logger.py
├── README.md
├── requirements.txt
├── .env
│
├── logs/
│   └── agent_log.txt
│
├── outputs/
│
├── sample_repo/
│   ├── demoapp.py
│   ├── democonfig.py
│   └── demotools.py
│
└── tools/
    ├── __init__.py
    ├── list_files.py
    ├── summarize.py
    ├── qa.py
    ├── read_files.py
```

---

## Features

### 1. Tool Routing

The LLM acts as the decision-making brain.

It decides which tool to invoke based on user input.

---

### 2. Repository File Listing

Lists all files inside the target repository.

Example:

```python
list_files("sample_repo")
```

---

### 3. File Summarization

Reads a file and generates a concise summary.

Example:

```python
summarize_file("sample_repo/demoapp.py")
```

---

### 4. Repository Question Answering

Answers questions using repository context.

Example:

```python
answer_ques("Where are API keys stored?", "sample_repo")
```

---

### 5. Logging

Every interaction is logged in:

```plaintext
logs/agent_log.txt
```

This captures:

- User query
- Tool selected
- Agent response
- Timestamp

---

## Tech Stack

- Python
- Gemini API
- python-dotenv
- JSON parsing
- File system traversal

---

## Installation

### 1. Clone repository

```bash
git clone <repo-url>
cd codebase-agent
```

---

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Add API key

Create `.env`

```env
OPENAI_API_KEY=your_api_key_here
```

---

## Running the Agent

Run:

```bash
python agent.py
```

Then enter a question:

```plaintext
Ask something about the repository:
```

Example:

```plaintext
Where are API keys stored?
```

---

## Sample Execution

Input:

```plaintext
Where are API keys stored?
```

Output:

```plaintext
AGENT RESPONSE:

API keys are stored in the configuration file...
```

---

## Agent Workflow

1. User enters query
2. LLM analyzes intent
3. LLM selects tool
4. Tool executes
5. Result returned
6. Interaction logged

---

## Learning Outcomes

This project demonstrates:

- Tool-using agents
- LLM routing
- Modular software design
- Repository analysis
- Logging and observability

---

## Future Improvements

Possible upgrades:

- Add semantic code search
- Support multiple repositories
- Add web interface
- Add vector database retrieval
- Improve context-aware reasoning

---

## Author

Daksh Pratap Singh

Agentic AI Internship Project
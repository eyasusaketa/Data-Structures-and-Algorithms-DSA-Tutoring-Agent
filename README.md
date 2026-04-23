# DSA Tutoring Agent

A terminal-based Data Structures and Algorithms (DSA) Tutoring Agent built with Python and LangChain. 

Unlike standard AI coding assistants that simply write out algorithms upon request, this agent uses the **Socratic Method** to guide students. By maintaining conversation context and offering hints, edge-case probing, and structural advice, it serves as a powerful study companion for computer science fundamentals, coding interviews, and deep algorithmic understanding.

## Features
- **Socratic Instruction**: Provides hints, guiding questions, and conceptual deep-dives rather than just outputting standard solutions.
- **Interactive Rich UI**: Uses `rich` to provide a visually appealing chat experience, complete with full markdown rendering for code and tables.
- **LangChain Memory**: Utilizes `ConversationBufferMemory` to remember context throughout the session.
- **Robust Architecture**: Modular setup with separated prompts, logging, and Pytest unit tests.

## Prerequisites
- Python 3.9+
- An API Key from OpenAI.

## Installation

1. **Clone or Download the Project**:
   ```bash
   # (Navigate to project folder)
   cd TutoringAgent
   ```

2. **Create a Virtual Environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Setup**:
   Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```
   Open `.env` and add your OpenAI API Key:
   ```env
   OPENAI_API_KEY=your-actual-api-key
   ```

## Usage

Start the agent session by running:
```bash
python main.py
```

You can chat with the Socratic AI directly in your terminal. For example:
- *"How do I design a binary search tree?"*
- *"Can you help me understand Dijkstra's algorithm?"*
- *"I'm stuck trying to reverse a linked list."*

Type `exit` or `quit` to end the session.

## Testing

To verify the installation and the base logic of the tutoring agent (using mocked API payloads):

```bash
python -m pytest tests/
```

## Logs
The agent writes detailed debug traces to `agent.log`. This file captures behind-the-scenes Langchain output and exception traces without polluting the clean interface of the terminal user interface.

## Technologies Used
- [Python](https://www.python.org/)
- [LangChain](https://python.langchain.com/) for orchestration and memory.
- [Rich](https://rich.readthedocs.io/en/stable/) for beautiful terminal UI rendering.
- [Pytest](https://docs.pytest.org/) for test coverage.

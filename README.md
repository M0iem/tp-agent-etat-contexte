# 🤖 TP Agent avec état et contexte - LangChain

This project explores the concepts of **LangChain agents** using context and state management.

The goal of this TP is to understand how agents can use external context, maintain state between conversations, and interact with tools.

---

## 📋 Prerequisites

- Python 3.8+
- [Ollama](https://ollama.ai/) installed
- LLM Model: `llama3.2:3b`

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/tp-agent-etat-contexte.git

cd tp-agent-etat-contexte
```

---

### Create virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Start Ollama

```bash
ollama serve
```

---

### Download the model

```bash
ollama pull llama3.2:3b
```

---

### Run the TP

```bash
python agent_tp.py
```

---

# 📚 TP Structure

| Part | Description |
|---|---|
| 1 | Creation of `ColourContext` using dataclass |
| 2 | Agent without tools |
| 3 | Agent with tools to read context |
| 4 | Context modification during invocation |
| 5 | Creation of custom state `CustomState` |
| 6 | Agent updating state with `update_favourite_colour` |
| 7 | Agent retrieving state with `read_favourite_colour` |

---

# 🛠️ Technologies Used

- **LangChain** - Framework for LLM applications
- **LangGraph** - Agent state management
- **Ollama** - Local LLM server
- **llama3.2:3b** - Language model
- **Python** - Programming language

---

# 📝 Concepts Explained

## Context

The context is information provided to the agent during each invocation.

It contains external information that tools can access and use.

Example:

```
User favourite colour: Blue
```

---

## State

The state is persistent information stored between invocations using the same `thread_id`.

It allows the agent to remember information during a conversation.

Example:

```
Favourite colour saved:
Blue
```

---

# 📁 Project Structure

```
tp-agent-etat-contexte/

├── agent_tp.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 📦 Dependencies

```
langchain-ollama>=0.1.0
langchain>=0.3.0
langgraph>=0.2.0
```

---

# 🔮 Future Improvements

- Add more tools to the agent
- Connect with different LLM models
- Add a graphical interface
- Improve memory management

---

# 🤝 Contribution

Contributions are welcome.

Feel free to open an issue or submit a pull request.

---

# 📝 License

MIT License

---

# 🏷️ Badges

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)

![LangChain](https://img.shields.io/badge/LangChain-0.3+-green.svg)

![Ollama](https://img.shields.io/badge/Ollama-llama3.2-orange.svg)

![License](https://img.shields.io/badge/License-MIT-blue.svg)

---

Made with ❤️ using LangChain
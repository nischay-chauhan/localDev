# 🏗️ LocalDev - The Autonomous AI Software Engineer

A local, free alternative to Devin. Give it a prompt like "Create a Snake game in Python" and it autonomously plans files, generates code, reviews for bugs, and writes everything to disk.

![Workflow Graph](docs/workflow_graph.png)

## ✨ Features

- **Autonomous Code Generation** - Plans and creates multi-file projects
- **Self-Review & Error Recovery** - LLM reviews code, fixes syntax errors automatically
- **Human-in-the-Loop** - Approve, reject, or provide custom feedback
- **Real File Output** - Actually writes files to your disk
- **Streamlit UI** - Visual split-screen interface for demos
- **100% Local & Free** - Uses Ollama for local LLM inference

## 🛠️ Tech Stack

- **LLM**: [Ollama](https://ollama.com) (qwen2.5-coder)
- **Orchestration**: [LangGraph](https://github.com/langchain-ai/langgraph)
- **UI**: Streamlit / Terminal
- **Language**: Python 3.10+

## 🚀 Quick Start

### Prerequisites

1. **Python 3.10+**
2. **Ollama** - Install from [ollama.com](https://ollama.com)

### Installation

```bash
git clone https://github.com/nischay-chauhan/DevCode.git
cd DevCode
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Start Ollama

```bash
ollama serve

ollama pull qwen2.5-coder
```

### Run LocalDev

**Terminal Mode:**
```bash
python main.py
```

**Streamlit UI:**
```bash
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

## 📁 Project Structure

```
DevCode/
├── main.py                      # Terminal entrypoint
├── app.py                       # Streamlit UI
├── requirements.txt
├── .streamlit/config.toml       # UI theme config
├── docs/
│   └── workflow_graph.png       # Graph visualization
├── output/                      # Generated files go here
└── src/localdev/
    ├── __init__.py
    ├── state.py                 # DevState definition
    ├── graph.py                 # LangGraph workflow
    ├── nodes/
    │   ├── architect.py         # Plans file structure
    │   ├── coder.py             # Generates code
    │   └── reviewer.py          # Reviews code quality
    └── tools/
        ├── file_writer.py       # Writes files to disk
        └── syntax_checker.py    # Validates Python syntax
```

## 🔄 Workflow

```
┌─────────────┐
│  Architect  │  Plans files needed
└──────┬──────┘
       ▼
┌─────────────┐
│    Coder    │◄─────────────┐  Generates code
└──────┬──────┘              │
       ▼                     │
┌─────────────┐              │
│  Reviewer   │──(feedback)──┘  Reviews quality
└──────┬──────┘
       ▼ (approved)
┌─────────────┐
│   Writer    │  Saves to disk
└──────┬──────┘
       ▼
┌─────────────┐
│   Checker   │──(error)────► Back to Coder
└──────┬──────┘
       ▼ (success)
    Next file or END
```

## 💡 Example Usage

```
Enter your task: Create a simple todo app with HTML, CSS, and JavaScript

Planned files: ['index.html', 'styles.css', 'script.js']
Generated code for index.html...
Review passed for index.html
Wrote output/index.html
...

Completed files: ['index.html', 'styles.css', 'script.js']
Check the 'output/' folder for your files!
```

## ⚙️ Configuration

### Change LLM Model

Edit `src/localdev/nodes/*.py` and update:
```python
llm = ChatOllama(model="your-model-name", temperature=0)
```

### Max Retries

Edit `src/localdev/graph.py`:
```python
MAX_RETRIES = 3  # Change this value
```

## 🤝 Human-in-the-Loop

When the reviewer finds issues, you'll be prompted:

```
Review feedback for main.py:
Missing import statement for 'os' module...

Accept AI feedback? (y/n/custom):
```

- `y` - Accept feedback, send back to coder
- `n` - Override, mark as approved anyway
- `<custom text>` - Use your own feedback instead

## 📝 License

MIT

## 🙏 Acknowledgments

- [LangChain](https://github.com/langchain-ai/langchain) - LLM framework
- [LangGraph](https://github.com/langchain-ai/langgraph) - Orchestration
- [Ollama](https://ollama.com) - Local LLM inference

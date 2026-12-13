# AXL Local AI

A lightweight, 100% local AI chat interface built with **Python**, **Streamlit**, **SQLite**, and **Ollama**.

## Project Structure

```text
axl_local_ai/
├── .streamlit/
│   └── config.toml
├── examples/
│   ├── coding_helper_prompt.txt
│   ├── study_notes_prompt.txt
│   └── sample_prompts.md
├── config.py
├── database.py
├── ai_engine.py
├── main.py
├── requirements.txt
├── install.bat
├── setup_model.bat
├── start.bat
└── README.md
```

## Quick Start (Windows)

1. Install [Ollama](https://ollama.com/download).
2. Run `install.bat` to create a virtual environment and install dependencies.
3. Run `setup_model.bat` to download the default local LLM (`llama3.2`).
4. Run `start.bat` to open the web interface at `http://localhost:8501`.

## Manual Start (macOS / Linux / Windows)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
ollama pull llama3.2
streamlit run main.py
```

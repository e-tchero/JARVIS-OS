# JARVIS OS - Autonomous Personal AI

A modular, multimodal AI assistant with voice, typing, and predictive capabilities.

## 🚀 Features

- **Hybrid Input**: Switch seamlessly between Voice 🎤 and Typing ⌨️.
- **Agentic Brain**: Plans complex tasks (Intent -> Plan -> Execute).
- **Vision**: Sees your screen and answers questions.
- **Predictive Engine**: Analyzes your habits and suggests next actions.
- **Security**: PIN-protected critical commands.
- **Local First**: Runs 100% offline with Ollama.

## 🛠️ Setup

1. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Setup Ollama (Required)**
   - Download and install [Ollama](https://ollama.com).
   - Pull the required models:
     ```bash
     ollama pull llama3.2
     ollama pull llava
     ```
   - Start the Ollama server:
     ```bash
     ollama serve
     ```

3. **Run Jarvis**
   ```bash
   python start.py
   ```
   This will start the backend server and open the Web UI in your browser.

## 📂 Project Structure

- `backend/`
  - `core/`: Brain logic (LLM, Planner, Memory, Predictor)
  - `services/`: Device control (Actions, Vision)
  - `routers/`: API endpoints
- `frontend/`: HTML/CSS/JS User Interface
- `data/`: Local storage for history and settings

## 🔮 Predictive Features

Jarvis watches your command history. If you frequently perform a sequence of actions (e.g., "Open Spotify" then "Open VS Code"), Jarvis will start suggesting the next step automatically in the UI.

## 🔒 Security

Default PIN is `1234`. You will be prompted for this when attempting sensitive system commands.

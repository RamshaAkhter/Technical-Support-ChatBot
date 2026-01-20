# Technical Support ChatBot 🛠️

A fast, specialized AI assistant designed to solve technical problems. Built with **Streamlit** and powered by **Groq**, this agent focuses strictly on coding errors, CLI issues, and environment configuration, providing instant streaming responses.

---

## Features

- ⚡ **Fast Inference:** Uses the Groq API for rapid responses.
- 🐍 **Code & Syntax Help:** specialized support for Python, Java, JavaScript, and more.
- 💻 **System & CLI Support:** Debugs command prompt errors and environment variable issues.
- 🛡️ **Guardrails:** The agent is system-prompted to strictly deny non-technical questions.
- 📡 **Streaming UI:** Real-time token streaming in the Streamlit interface.

---

## Project Structure

```text
.
├── app.py              # Frontend: Streamlit UI and input handling
├── agent.py            # Backend: Groq client and system prompt logic
├── .env                # Environment variables (API Keys)
└── requirements.txt    # Python dependencies

```

---

## Prerequisites

* Python 3.8+
* [Groq API Key](https://console.groq.com/)

---

## Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <repo-folder>

```

### 2. Create a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate

```

### 3. Install dependencies

```bash
pip install -r requirements.txt

```

*(If you haven't created `requirements.txt` yet, install these manually:)*

```bash
pip install streamlit groq python-dotenv

```

---

## Configuration

Create a `.env` file in the root directory and add your Groq API Key:

```env
GROQ_API_KEY=gsk_...

```

⚠️ **Note:** Never commit your `.env` file to GitHub.

---

## Usage

Run the application using Streamlit:

```bash
streamlit run app.py

```

1. The web interface will open in your browser.
2. Enter a technical error message or code snippet.
3. Click **"Get Answer"** to see the solution stream in real-time.

---

## Customization

You can modify the behavior in `agent.py`:

* **Model:** Change `model="openai/gpt-oss-20b"` to other Groq-supported models (e.g., `llama3-70b-8192` or `mixtral-8x7b-32768`) if needed.
* **System Prompt:** Edit the `content` in the `messages` list to adjust the agent's personality or strictness.

---

## License

MIT License. See `LICENSE` for details.
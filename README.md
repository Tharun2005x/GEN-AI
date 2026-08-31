# 🧠 GEN-AI: Generative AI & LLM Applications

A collection of Generative AI applications, interactive chatbots, and structured data extraction pipelines built with **LangChain**, **Pydantic**, and multi-provider LLMs (**Mistral AI**, **Google Gemini**, **Groq**, and **Hugging Face**).

---

## 🚀 Key Features & Modules

| Module | File | Interface | Description |
|---|---|---|---|
| **💊 MediAssist (Web UI)** | `UIchatbot.py` | Streamlit Web App | Interactive medical information assistant returning validated JSON responses. |
| **💊 MediAssist (CLI)** | `medical_chatbot.py` | Terminal / CLI | Structured AI medical assistant with safety guardrails and JSON schema output. |
| **🎬 Movie Sage** | `moviegenai.py` | Terminal / CLI | Extracts structured movie metadata, cast, genres, sentiment, and summary from raw text. |
| **🤖 Angry Chatbot** | `chatbot.py` | Terminal / CLI | Persona-driven interactive chatbot demonstrating LangChain message state management. |
| **🔬 Multi-Model Lab** | `chat.py` | Script | Multi-provider experiments across Google Gemini, Mistral AI, Groq, and Hugging Face. |

---

## 📂 Project Structure

```text
gen ai/
├── UIchatbot.py          # Streamlit Web UI for MediAssist
├── medical_chatbot.py    # CLI version of MediAssist with structured Pydantic output
├── moviegenai.py         # Structured movie metadata & sentiment extractor
├── chatbot.py            # Interactive persona-based CLI chatbot
├── chat.py               # Multi-LLM provider testing script
├── requirements.txt      # Python dependencies
├── .env.example          # Template for environment variables
└── README.md             # Project documentation
```

---

## 🛠️ Tech Stack

- **Frameworks & Orchestration**: [LangChain](https://www.langchain.com/), [LangChain Core](https://python.langchain.com/)
- **Data Validation & Schemas**: [Pydantic v2](https://docs.pydantic.dev/)
- **Frontend / UI**: [Streamlit](https://streamlit.io/)
- **LLM Providers**:
  - [Mistral AI](https://mistral.ai/) (`mistral-small-2603`)
  - [Google Gemini](https://ai.google.dev/) (`gemini-2.5-flash`, `gemini-3.7-flash`)
  - [Groq](https://groq.com/)
  - [Hugging Face Hub](https://huggingface.co/) (`DeepSeek-V3-0324`)

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Tharun2005x/GEN-AI.git
cd GEN-AI
```

### 2. Create and Activate Virtual Environment
```bash
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory (you can copy `.env.example`):
```bash
cp .env.example .env
```

Add your API keys to `.env`:
```env
GOOGLE_API_KEY="your_google_gemini_api_key_here"
MISTRAL_API_KEY="your_mistral_api_key_here"
GROQ_API_KEY="your_groq_api_key_here"
HUGGINGFACEHUB_API_KEY="your_huggingface_token_here"
```

---

## 📖 Usage Guide

### 1. Run MediAssist Web UI (Streamlit)
```bash
streamlit run UIchatbot.py
```
Opens an interactive web dashboard in your browser (`http://localhost:8501`) where you can ask medical questions and inspect real-time JSON responses.

### 2. Run MediAssist CLI
```bash
python medical_chatbot.py
```
CLI tool that enforces safety guidelines and outputs structured health information in JSON.

### 3. Run Movie Sage (Structured Extraction)
```bash
python moviegenai.py
```
Paste a movie paragraph or review to get structured metadata (genre, cast, sentiment, summary, and bullet points) formatted as JSON.

### 4. Run Angry Chatbot
```bash
python chatbot.py
```

---

## ⚠️ Disclaimer

The **MediAssist** tool is intended strictly for **educational and informational purposes only**. It does not provide medical diagnoses, treatment plans, or prescription recommendations. Always consult a licensed medical professional for personal health concerns.

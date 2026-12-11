# 🎬 AI Movie Intelligence Extractor

**Movie Info Extractor** is a Generative AI web application that converts unstructured movie paragraphs, reviews, or synopses into clean, validated, type-safe structured data.

Built using **LangChain**, **Pydantic**, **Google Gemini**, and **Streamlit**, it bridges the gap between raw LLM text generation and reliable, schema-enforced software outputs.

---

## ✨ Features
- **Structured Metadata Extraction:** Automatically parses **Title**, **Release Year**, **Director**, **Cast**, **Genres**, **Rating**, and a **Concise Summary** from any block of text.
- **Type-Safe Output Validation:** Uses Pydantic schemas (`Optional[int]`, `List[str]`, `Optional[float]`) via `PydanticOutputParser` so missing fields never break the UI.
- **Interactive Dashboard:** Clean Streamlit interface with live metrics, formatted summaries, and an expandable **Raw JSON Output** inspector.

---

## 🛠️ Tech Stack
- **LLM:** Google Gemini (`gemini-3.5-flash-lite`)
- **Orchestration & Parsing:** LangChain (`ChatPromptTemplate`, `PydanticOutputParser`)
- **Data Validation:** Pydantic
- **Frontend UI:** Streamlit
- **Environment Management:** `python-dotenv`

---

## 📂 Project Structure
```text
Movie-Info-Extractor/
├── app.py              # Streamlit web application UI
├── core.py             # CLI version for terminal-based extraction
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes .env, .venv, and __pycache__
└── README.md           # Project documentation

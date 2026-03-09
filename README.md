# 🇮🇳 Multilingual Government Scheme Assistant

> An AI-powered assistant that helps Indian citizens discover, understand, and apply for government welfare schemes — in **any Indian language**.

---

## ✨ Features

| Feature | Details |
|---|---|
| 💬 **Multilingual Chat** | Ask in Hindi, Telugu, Tamil, Bengali, Marathi, Gujarati, and more |
| 🔍 **Semantic Search** | RAG-powered retrieval using Sentence Transformers + cosine similarity |
| ✅ **Eligibility Checker** | Profile-based eligibility analysis across 20+ schemes |
| 📋 **Scheme Browser** | Filterable, searchable directory of all central schemes |
| 🌐 **Translation** | Auto-detect language → process in English → respond in user's language |
| 🤖 **LLM Integration** | OpenAI GPT or Google Gemini (with rule-based fallback) |

---

## 🚀 Quick Start

### 1. Clone and Install

```bash
git clone <repo-url>
cd gov_scheme_assistant

python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
cp .env.example .env
# Edit .env and add your OpenAI or Gemini API key
```

> **Note:** The app works without any API key (rule-based fallback), but LLM keys give much richer, conversational answers.

### 3. Run

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**

---

## 🏗️ Project Structure

```
gov_scheme_assistant/
├── app.py                   # Main Streamlit app (UI + routing)
├── requirements.txt         # Python dependencies
├── .env.example             # API key template
└── utils/
    ├── scheme_data.py       # 20+ scheme definitions (data layer)
    ├── language_utils.py    # Language detection + translation
    ├── rag_engine.py        # Embeddings + retrieval + LLM generation
    └── eligibility.py       # Rule-based eligibility analyzer
```

---

## 🔧 System Architecture

```
User Input (any language)
    │
    ▼
Language Detection (langdetect)
    │
    ▼
Translation → English (deep-translator / googletrans)
    │
    ▼
Query Embedding (Sentence Transformers: all-MiniLM-L6-v2)
    │
    ▼
Vector Search (cosine similarity over scheme corpus)
    │
    ▼
LLM Answer Generation (OpenAI / Gemini / Rule-based)
    │
    ▼
Translation → User's Language
    │
    ▼
Display Response
```

---

## 🌐 Supported Languages

Hindi, English, Telugu, Tamil, Bengali, Marathi, Gujarati, Kannada, Malayalam, Punjabi, Urdu, Odia

---

## 📋 Covered Schemes (20+)

- PM-KISAN, Kisan Credit Card, MGNREGA (Agriculture & Rural)
- Ayushman Bharat PMJAY (Health)
- NSP Scholarships, PMKVY, Startup India (Education & Youth)
- PMAY-G, PMAY-U (Housing)
- PM Mudra, Stand-Up India (Business & Entrepreneurship)
- Sukanya Samriddhi, Beti Bachao (Women & Girls)
- PMSBY, PMJJBY, Atal Pension (Insurance & Pension)
- PM Ujjwala, PMGKAY, DigiGaon (Energy, Food, Digital)
- IGNOAPS (Senior Citizens)

---

## 🔮 Future Enhancements

- [ ] Voice input/output (speech-to-text + TTS)
- [ ] Mobile app (React Native / Flutter)
- [ ] Real-time government API integration
- [ ] Offline mode (quantized LLM)
- [ ] Personalized notifications
- [ ] PDF application form auto-fill

---

## 📦 Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Language Detection | langdetect |
| Translation | deep-translator (Google Translate API) |
| Embeddings | Sentence Transformers (all-MiniLM-L6-v2) |
| Vector Search | Cosine similarity (NumPy) / ChromaDB |
| LLM | OpenAI GPT-3.5 / Google Gemini Pro |
| Config | python-dotenv |

---

## 📄 License

For educational and research purposes. Government scheme data sourced from official Indian government portals.

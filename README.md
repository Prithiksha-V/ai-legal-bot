# LexAI — AI-Powered Legal Assistant

![Status](https://img.shields.io/badge/status-active-success) ![License](https://img.shields.io/badge/license-MIT-blue)

LexAI is an AI-powered legal assistant focused on **Indian law** — covering cybercrime, women's safety, and digital rights. Powered by **Google Gemini 2.5 Flash**, it helps users understand their legal rights and options through a conversational interface.

---

## Features

| Feature | Description |
|---|---|
| 💬 Legal Chat | Ask legal questions in plain language; get structured guidance with relevant law sections |
| 🎤 Voice Support | Speak your questions; hear responses via text-to-speech |
| 📰 News Feed | Live legal news with article tracking |
| 🔍 Scam Detector | Paste a suspicious message for instant AI analysis |
| 📚 Legal Database | Built-in coverage of IT Act 2000, IPC, BNS, and women-specific laws |

---

## Tech Stack

**Frontend:** React 18 + Vite + Lucide React + Axios  
**Backend:** Python 3.9+ · Flask · Flask-CORS · Google GenAI SDK · python-dotenv  
**AI Model:** Google Gemini 2.5 Flash

---

## Quick Start

### Prerequisites
- Node.js ≥ 16
- Python ≥ 3.9
- [Gemini API Key](https://makersuite.google.com/app/apikey)

### 1 · Backend Setup
```bash
cd backend
python -m venv venv && venv\Scripts\activate   # Windows
pip install flask flask-cors google-genai python-dotenv
echo GEMINI_API_KEY=your_key_here > .env
python app.py
# → http://localhost:5000
```

### 2 · Frontend Setup
```bash
cd frontend
npm install
npm run dev
# → http://localhost:5173
```

---

## API Reference

```http
POST /api/chat         # Send a legal question
GET  /api/news         # Fetch legal news
GET  /api/tracked-news # Get tracked articles
```

---

## Legal Coverage

- **IT Act 2000** — Sec 66C (Identity Theft), 66D (Fraud), 66E (Privacy)
- **IPC** — Sec 503 (Intimidation), 509 (Harassment), 354A (Sexual Harassment), 354D (Stalking)
- **BNS** — Modern criminal law framework

---

## Environment Variables

Create `backend/.env`:
```
GEMINI_API_KEY=your_key_here
FLASK_ENV=development
```

---

## Project Status

- ✅ Chat, Scam Detection, News Tracking, Voice I/O
- 🔄 Mobile Optimization · Multi-language Support · Case Analytics *(planned)*

---

## Disclaimer

LexAI provides **informational guidance only** — not a substitute for qualified legal advice. Always consult a licensed attorney for formal legal matters.

---


 · Last updated: April 2026*

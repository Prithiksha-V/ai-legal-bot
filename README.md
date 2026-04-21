# LexAI - AI-Powered Legal Assistant

![LexAI Logo](https://img.shields.io/badge/LexAI-Legal%20Assistant-blue)
![Build Status](https://img.shields.io/badge/status-active-success)
![License](https://img.shields.io/badge/license-MIT-blue)

---

## 🎯 Overview

**LexAI** is an intelligent legal assistant platform designed to provide accessible legal guidance on Indian law, with specialized expertise in **cybercrime, women safety, and digital rights**. Powered by Google's Gemini AI model, LexAI combines natural language processing with a comprehensive legal knowledge base to help users understand their legal rights and options.

Whether you're dealing with online fraud, identity theft, harassment, or any cybercrime-related concern, LexAI provides structured legal guidance backed by relevant Indian law sections and actionable recommendations.

---

## ✨ Key Features

### 📱 Intelligent Chat Interface
- **Real-time conversational AI** - Ask questions about legal matters in natural language
- **Structured legal responses** - Organized guidance mapped to relevant Indian law sections
- **Context-aware answers** - AI understands problem types and provides targeted legal advice

### 🎤 Multimodal Input
- **Voice input support** - Ask questions using speech recognition
- **Text-to-speech responses** - Listen to legal guidance
- **Hover tooltips** - Understand legal terms instantly

### 📰 Legal News Tracking
- **Real-time legal news updates** - Stay informed about recent laws and precedents
- **Tracked articles** - Save and organize important legal news items
- **Filtered content** - Focus on cybercrime and women safety topics

### 📚 Referenced Legal Database
Built-in knowledge base covering:
- **IT Act 2000 Sections** - Digital crime laws
- **Indian Penal Code (IPC)** - Criminal law sections
- **Bharatiya Nyaya Sanhita (BNS)** - Modern legal framework
- **Women-specific protections** - Sexual harassment, stalking, privacy laws

### 🛡️ Scam Analysis
- Paste suspicious messages for automated analysis
- Detection of common scam patterns
- Recommended actions and law sections

### 💾 Persistent Data
- Chat history preservation
- Saved news articles
- User preferences tracking

---

## 🚀 Tech Stack

### Frontend
- **React 18.2** - UI library with hooks
- **Vite** - Lightning-fast build tool
- **Lucide React** - Beautiful icon library
- **Axios** - HTTP client
- **CSS3** - Modern styling

### Backend
- **Python 3.9+** - Programming language
- **Flask** - Lightweight web framework
- **Flask-CORS** - Cross-origin resource sharing
- **Google Generative AI SDK** - Gemini API integration
- **python-dotenv** - Environment variable management

### AI Model
- **Google Gemini 2.5 Flash** - State-of-the-art language model

---

## 📋 Project Structure

```
lexai/
├── backend/
│   ├── app.py                 # Flask application & routes
│   ├── news_handler.py        # Legal news aggregation
│   ├── server.py              # Server configuration
│   └── .env                   # Environment variables
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Main React component
│   │   ├── App.css            # Component styles
│   │   ├── index.css          # Global styles
│   │   └── main.jsx           # React entry point
│   ├── public/                # Static assets
│   ├── package.json           # Dependencies
│   ├── vite.config.js         # Vite configuration
│   └── index.html             # HTML template
├── databases.txt              # Legal knowledge base
├── check_models.py            # Model verification script
└── README.md                  # This file
```

---

## ⚙️ Installation

### Prerequisites
- **Node.js** (v16.0.0 or higher)
- **Python** (v3.9 or higher)
- **pip** (Python package manager)
- **Google Gemini API Key** [Get one here](https://makersuite.google.com/app/apikey)

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install flask flask-cors google-genai python-dotenv
   ```

4. **Create `.env` file:**
   ```bash
   echo GEMINI_API_KEY=your_api_key_here > .env
   ```

5. **Run the server:**
   ```bash
   python app.py
   ```
   Backend will start on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```
   Frontend will start on `http://localhost:5173`

4. **Build for production:**
   ```bash
   npm run build
   ```

---

## 🎮 Usage

### Starting the Application

1. **Terminal 1 - Start Backend:**
   ```bash
   cd backend
   python app.py
   ```

2. **Terminal 2 - Start Frontend:**
   ```bash
   cd frontend
   npm run dev
   ```

3. **Open Browser:**
   Navigate to `http://localhost:5173`

### Using LexAI

#### 💬 Legal Chat
- Type your legal question in the chat input
- LexAI analyzes the situation and provides structured guidance
- Responses include relevant law sections and recommended actions

#### 🎤 Voice Interaction
- Click the microphone icon to enable voice input
- Speak your question clearly
- Click send to process
- Enable speaker icon to hear responses

#### 📰 News Feed
- Switch to "News" tab to see latest legal updates
- Track important articles by clicking the star icon
- View tracked articles in the "Tracked" tab

#### 🔍 Scam Analysis
- Paste suspicious messages or content
- LexAI identifies potential scams
- Get information on relevant laws and actions

---

## 📖 API Endpoints

### Chat Endpoint
```http
POST /api/chat
Content-Type: application/json

{
  "message": "I received a fake profile using my photos"
}
```

**Response:**
```json
{
  "response": "This appears to be Identity Theft...",
  "section": "IT Act 2000 - Section 66C",
  "actions": ["Report immediately", "Enable 2FA", "...]"
}
```

### News Endpoint
```http
GET /api/news
```

### Tracked News Endpoint
```http
GET /api/tracked-news
```

---

## 🔒 Legal Coverage

### Cybercrime (IT Act 2000)
- **Sec 66C** - Identity Theft
- **Sec 66D** - Online Fraud
- **Sec 66E** - Privacy Violation

### Criminal Offenses (IPC)
- **Sec 503** - Criminal Intimidation
- **Sec 509** - Cyber Harassment
- **Sec 354A** - Sexual Harassment
- **Sec 354D** - Stalking

### Actions Covered
- Immediate response procedures
- Evidence preservation
- Complaint filing
- Blocking & account security
- Digital safety measures

---

## 🔐 Security & Privacy

- **API Key Protection** - Never commit `.env` files
- **CORS Enabled** - Secure cross-origin requests
- **User Privacy** - Chat history stored locally
- **No Data Retention** - Conversations not logged on server
- **Secure Authentication** - API key validated on every request

---

## 🛠️ Development

### Project Setup for Development
```bash
git clone <repository-url>
cd lexai
npm install
pip install -r requirements.txt
```

### Running Tests
```bash
python check_models.py  # Verify Gemini model availability
```

### Environment Variables
Create `.env` in backend directory:
```
GEMINI_API_KEY=your_key_here
FLASK_ENV=development
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the repository**
2. **Create feature branch:** `git checkout -b feature/AmazingFeature`
3. **Commit changes:** `git commit -m 'Add AmazingFeature'`
4. **Push to branch:** `git push origin feature/AmazingFeature`
5. **Open Pull Request**

### Code Standards
- Follow PEP 8 for Python
- Use React hooks for new components
- Add comments for complex logic
- Test with various input scenarios

---

## 📝 Legal Disclaimer

**LexAI is an informational tool, not a substitute for professional legal advice.** While we strive for accuracy, legal matters are complex and jurisdiction-specific. Always consult with a qualified legal professional for:
- Critical legal decisions
- Court proceedings
- Formal complaints
- Case strategy

This tool is designed to provide guidance on Indian law and cybercrime-related issues.

---

## 🚨 Reporting Issues

Found a bug or inaccuracy? Please:
1. Check existing issues
2. Provide detailed description
3. Include steps to reproduce
4. Suggest a fix if possible

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👥 Support & Contact

For questions, suggestions, or support:
- **Email:** support@lexai.com
- **Documentation:** [Full Docs](./docs)
- **Issues:** GitHub Issues
- **Discussions:** GitHub Discussions

---

## 🙏 Acknowledgments

- **Google Gemini AI** - For powerful language model
- **Indian Legal System Resources** - Database inspiration
- **Open Source Community** - Libraries and tools

---

## 📊 Project Status

- ✅ Core Chat Functionality
- ✅ Legal Database Integration
- ✅ News Aggregation
- ✅ Voice Input/Output
- 🔄 Mobile Optimization (In Progress)
- 🔄 Multi-language Support (Planned)
- 🔄 Case History Analytics (Planned)

---

**Made with ❤️ for justice and accessibility**

*Last Updated: April 2026*

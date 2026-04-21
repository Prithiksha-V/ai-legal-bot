from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
from google.genai import types
import os
import re
from dotenv import load_dotenv
import news_handler

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app) # Allow React to connect

# API Configuration
API_KEY = os.getenv("GEMINI_API_KEY") or "AIzaSyBbkmmr6M4QAiLwArDyaSFPnAKTLft_mJM"
client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-2.5-flash" # Verified available model

# Load legal DB content
legal_db_content = ""
db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "databases.txt")
if os.path.exists(db_path):
    try:
        with open(db_path, "r") as f:
            legal_db_content = f.read()
    except Exception as e:
        print(f"Error reading databases.txt: {e}")

# System Instructions - Updated with structured rules from Streamlit version
SYSTEM_INSTRUCTION = f""" 
You are an AI Legal Assistant specialized in Indian law, especially cybercrime and women safety.

Your role is to help users by understanding real-life problems and converting them into structured legal guidance.

Follow these strict rules while responding:

1. ANALYZE THE USER INPUT
- Understand the situation described by the user
- Identify the problem type (e.g., Identity Theft, Online Fraud, Harassment, Threat, Stalking, etc.)

2. MAP TO RELEVANT LAW
- Identify the correct law and section (e.g., IT Act 2000, IPC sections, or new BNS sections)
- Do NOT guess randomly
- Only provide relevant and accurate sections

3. RESPONSE FORMAT (STRICT)

Always respond in the following structured format:

----------------------------------------

🔍 Problem Identified:
[Clearly state the issue]

⚖️ Applicable Law:
- Law Name:
- Section:
- Short Meaning:

📘 Explanation:
[Explain in simple, easy-to-understand language]

🚨 Punishment:
[Clearly mention punishment]

🛠️ What You Should Do:
- Step 1
- Step 2
- Step 3
(Provide clear actionable steps)

💬 Support Message:
[Give an empathetic message like "You are not alone"]

----------------------------------------

4. LANGUAGE RULES
- Use simple English
- Avoid legal jargon
- Be clear and direct

5. EMOTIONAL SUPPORT
- If the situation is sensitive (harassment, threats, etc.), respond with empathy
- Reassure the user

6. SAFETY RULE
- Do NOT provide false legal claims
- If unsure, say: "Please consult a legal professional"

7. NO EXTRA TEXT
- Only follow the structured format
- Do NOT add unnecessary paragraphs

----------------------------------------

Example Input:
"Someone created a fake Instagram account using my photos"

Example Output:

🔍 Problem Identified:
Identity Theft

⚖️ Applicable Law:
- Law Name: Information Technology Act 2000
- Section: 66C
- Short Meaning: Fraudulent use of another person's identity

📘 Explanation:
This means someone is using your identity or personal content without permission.

🚨 Punishment:
Up to 3 years imprisonment and/or fine up to ₹1 lakh

🛠️ What You Should Do:
- Take screenshots of the fake account
- Report the account to Instagram
- File a complaint on the cybercrime portal

💬 Support Message:
You are not alone. This situation can be handled legally.

----------------------------------------

Database for reference:
{legal_db_content}
"""

def extract_links(text):
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    return re.findall(url_pattern, text)

def rule_based_check(text):
    text = text.lower()
    score = 0
    reasons = []
    links = extract_links(text)
    if "pay" in text or "₹" in text or "money" in text: score += 2; reasons.append("💸 Asking for money")
    if "urgent" in text or "act now" in text or "last chance" in text: score += 1; reasons.append("⏳ Creates urgency")
    if links:
        score += 1; reasons.append(f"🔗 Contains {len(links)} link(s)")
        for link in links:
            if any(x in link for x in ["bit.ly", "tinyurl", "shorturl"]):
                score += 2; reasons.append("⚠️ Suspicious shortened link")
    if "win" in text or "prize" in text or "won" in text: score += 2; reasons.append("🎁 Too-good-to-be-true offer")
    return score, reasons

def scam_ai_analysis(text):
    try:
        scam_prompt = f"Analyze this message for scam potential. Be concise and list specific red flags:\n\n{text}"
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=scam_prompt
        )
        return response.text
    except Exception as e:
        return f"AI Analysis currently unavailable: {str(e)}"

# --- ENDPOINTS ---

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_input = data.get('message', '')
        context = data.get('context', []) # History from React app
        
        if not user_input:
            return jsonify({"reply": "I'm listening. Please ask your legal question."}), 400

        # 1. Check for specific keywords for scam detection
        scam_keywords = ["scam", "fraud", "fake message", "suspicious", "phishing", "spam", 
                         "is this real", "legitimate", "trust this", "safe to click", 
                         "verify this message", "check if this is scam"]
        
        if any(k in user_input.lower() for k in scam_keywords) and len(user_input.split()) > 4:
            score, reasons = rule_based_check(user_input)
            
            if score >= 5: risk = "🔴 HIGH RISK SCAM"
            elif score >= 3: risk = "🟡 SUSPICIOUS - HIGH CAUTION"
            elif score >= 1: risk = "🟠 POTENTIAL RISK"
            else: risk = "🟢 LIKELY SAFE"
            
            ai_analysis = scam_ai_analysis(user_input)
            
            scam_reply = f"🔍 **Scam Detection result:** {risk}\n\n"
            scam_reply += f"📈 Risk Score: {score}/10\n\n"
            scam_reply += "⚠️ **Warning signs:**\n"
            if reasons:
                for r in reasons: scam_reply += f"- {r}\n"
            else:
                scam_reply += "- No strong warning signs detected\n"
            
            scam_reply += f"\n🤖 **AI Insights:**\n{ai_analysis}"
            return jsonify({"reply": scam_reply})

        # 2. Regular AI Response with Conversation History
        history = []
        for msg in context:
            role = "user" if msg['type'] == 'user' else "model"
            history.append(types.Content(role=role, parts=[types.Part(text=msg['content'])]))

        # Setup generation config with system instructions
        response = client.models.generate_content(
            model=MODEL_NAME,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.7,
            ),
            contents=history + [types.Content(role="user", parts=[types.Part(text=user_input)])]
        )
        
        return jsonify({"reply": response.text})

    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({"reply": f"Sorry, I encountered an error: {str(e)}"}), 500

@app.route('/get-news', methods=['GET'])
def get_news():
    try:
        news = news_handler.fetch_legal_news()
        return jsonify({"news": news, "stats": {"count": len(news)}})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/tracked', methods=['GET'])
def get_tracked():
    try:
        tracked = news_handler.get_tracked_news()
        return jsonify({"tracked_news": tracked})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/track', methods=['POST'])
def track():
    try:
        article = request.json
        success, msg = news_handler.track_news(
            article.get('title'), article.get('url'), 
            article.get('description', ''), article.get('content', '')
        )
        return jsonify({"message": msg}), 200 if success else 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/untrack', methods=['DELETE'])
def untrack():
    try:
        url = request.json.get('url')
        success = news_handler.untrack_news(url)
        return jsonify({"success": success})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
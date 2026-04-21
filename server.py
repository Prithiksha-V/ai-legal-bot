from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai_old
from google import genai as genai_new
import re
import os
from pymongo import MongoClient
import news_handler
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# API KEY - Loaded from .env
API_KEY = os.getenv("GEMINI_API_KEY") 

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Configure Gemini
genai_old.configure(api_key=API_KEY)
voice_client = genai_new.Client(api_key=API_KEY)

# MongoDB connection
mongo_client = MongoClient('mongodb://localhost:27017/')
db = mongo_client.new_local_db
chat_collection = db.chats

# Read legal databases
with open("databases.txt", "r") as f:
    data = f.read()

legal_prompt = f""" 
You are an AI Legal Assistant specialized in Indian law, especially cybercrime and women safety.

{data}

Always respond in the following structured format:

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

💬 Support Message:
[Give an empathetic message]
"""

legal_model = genai_old.GenerativeModel(
    model_name='gemini-2.5-flash',
    system_instruction=legal_prompt
)

# Helper functions from original app.py
def extract_links(text):
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    return re.findall(url_pattern, text)

def rule_based_check(text):
    text = text.lower()
    score = 0
    reasons = []
    links = extract_links(text)
    if "pay" in text or "₹" in text: score += 2; reasons.append("Asking for money")
    if "urgent" in text or "act now" in text: score += 1; reasons.append("Creates urgency")
    if links:
        score += 1; reasons.append(f"Contains {len(links)} link(s)")
        for link in links:
            if any(x in link for x in ["bit.ly", "tinyurl", "shorturl"]): score += 2; reasons.append("Shortened link")
    if any(x in text for x in ["win", "prize"]): score += 2; reasons.append("Too good to be true")
    return score, reasons

def scam_ai_analysis(text):
    scam_prompt = f"Analyze this message and detect if it's a scam:\nMessage: {text}\nRespond with level, reason, flags, and actions."
    scam_model = genai_old.GenerativeModel('gemini-2.5-flash')
    response = scam_model.generate_content(scam_prompt)
    return response.text

@app.route('/api/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    
    # Store user message in MongoDB
    chat_collection.insert_one({"role": "user", "content": user_input})
    
    response = legal_model.generate_content(user_input)
    assistant_response = response.text
    
    # Store assistant response in MongoDB
    chat_collection.insert_one({"role": "assistant", "content": assistant_response})
    
    return jsonify({"response": assistant_response})

@app.route('/api/scam-detect', methods=['POST'])
def scam_detect():
    text = request.json.get('text')
    score, reasons = rule_based_check(text)
    ai_analysis = scam_ai_analysis(text)
    
    risk = "🔴 HIGH" if score >= 5 else "🟡 MEDIUM" if score >= 3 else "🟠 LOW" if score >= 1 else "🟢 SAFE"
    return jsonify({
        "risk": risk,
        "score": score,
        "reasons": reasons,
        "ai_analysis": ai_analysis
    })

@app.route('/api/news/latest', methods=['GET'])
def get_latest_news():
    news = news_handler.fetch_legal_news()
    return jsonify(news)

@app.route('/api/news/tracked', methods=['GET'])
def get_tracked_news():
    news = news_handler.get_tracked_news()
    return jsonify(news)

@app.route('/api/news/track', methods=['POST'])
def track_news():
    article = request.json
    success, msg = news_handler.track_news(
        article['title'], article['url'], article.get('description', ''), article.get('content', '')
    )
    return jsonify({"success": success, "message": msg})

@app.route('/api/news/untrack', methods=['DELETE'])
def untrack_news():
    url = request.args.get('url')
    success = news_handler.untrack_news(url)
    return jsonify({"success": success})

if __name__ == '__main__':
    app.run(debug=True, port=5000)

import os
import requests
from pymongo import MongoClient
from urllib.parse import quote_plus
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB connection
# Using the same database as LegalNewsTracker/app.py
client = MongoClient('mongodb://localhost:27017/')
db = client.new_local_db
tracked_collection = db.tracked

# News API key
NEWS_API_KEY = "da9957c73a8746678022daf64a6e3f95" # From LegalNewsTracker/.env

def fetch_legal_news():
    """Fetches news with priority: Tamil Nadu > India > International"""
    if not NEWS_API_KEY:
        print("Error: NEWS_API_KEY not found.")
        return []

    queries = [
        "Tamil Nadu court OR Chennai crime OR Madurai case",
        "India supreme court OR India high court verdict",
        "court case legal India",
        "crime arrest police India"
    ]
    
    all_articles = []
    seen_urls = set()
    
    tn_keywords = ["tamil nadu", "chennai", "madurai", "coimbatore", "trichy"]
    india_keywords = ["india", "delhi", "mumbai", "supreme court", "high court"]
    
    for query in queries:
        url = f"https://newsapi.org/v2/everything?q={quote_plus(query)}&language=en&sortBy=publishedAt&pageSize=50&apiKey={NEWS_API_KEY}"
        
        try:
            response = requests.get(url, timeout=10)
            data = response.json()
            
            if data.get('status') == 'ok':
                for article in data.get('articles', []):
                    url_article = article.get('url')
                    if url_article in seen_urls:
                        continue
                    
                    title = article.get('title', '') or ''
                    desc = article.get('description', '') or ''
                    text = (title + " " + desc).lower()
                    
                    # Score based on location
                    score = 1
                    if any(kw in text for kw in tn_keywords):
                        score = 3
                        if "chennai" in text:
                            score = 4
                    elif any(kw in text for kw in india_keywords):
                        score = 2
                    
                    all_articles.append({
                        "title": title,
                        "description": desc or "No description available.",
                        "content": article.get('content') or "Detailed content not available.",
                        "url": url_article,
                        "score": score
                    })
                    seen_urls.add(url_article)
                    
        except Exception as e:
            print(f"Query error for {query}: {e}")
            continue
    
    # Remove duplicates and sort
    unique_articles = {article['url']: article for article in all_articles}.values()
    sorted_articles = sorted(unique_articles, key=lambda x: x['score'], reverse=True)
    
    # Take top 20
    top_articles = sorted_articles[:20]
    
    # Remove score field
    for article in top_articles:
        article.pop('score')
    
    return top_articles

def track_news(title, url, description, content):
    """Saves a news item to MongoDB."""
    try:
        if tracked_collection.find_one({"url": url}):
            return False, "News is already being tracked!"
            
        tracked_collection.insert_one({
            "title": title, 
            "url": url,
            "description": description,
            "content": content,
            "tracked_at": os.popen('date /t').read().strip() # Simple timestamp for Windows
        })
        print(f"Tracking added: {title}")
        return True, "Successfully tracked news!"
    except Exception as e:
        print(f"Tracking error: {e}")
        return False, str(e)

def untrack_news(url):
    """Removes a news item from MongoDB."""
    try:
        result = tracked_collection.delete_one({"url": url})
        if result.deleted_count > 0:
            print(f"Tracking removed for URL: {url}")
            return True
        return False
    except Exception as e:
        print(f"Untracking error: {e}")
        return False

def get_tracked_news():
    """Retrieves all tracked news from MongoDB."""
    try:
        return list(tracked_collection.find({}, {'_id': 0}))
    except Exception as e:
        print(f"Error fetching tracked news: {e}")
        return []

if __name__ == "__main__":
    print("Fetching news...")
    news = fetch_legal_news()
    print(f"Found {len(news)} articles.")
    for n in news[:3]:
        print(f"- {n['title']}")

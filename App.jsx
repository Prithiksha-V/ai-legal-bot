import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import { 
  Scale, 
  MessageSquare, 
  Newspaper, 
  Star, 
  LayoutDashboard, 
  User, 
  ShieldCheck, 
  Search, 
  Mic, 
  Send, 
  Trash2, 
  ExternalLink, 
  AlertOctagon, 
  BookOpen, 
  Gavel, 
  Handshake,
  Wallet,
  Bot
} from 'lucide-react';
import './App.css';

const App = () => {
  const [activeTab, setActiveTab] = useState('chat');
  const [news, setNews] = useState([]);
  const [trackedNews, setTrackedNews] = useState([]);
  const [messages, setMessages] = useState([
    {
      id: 1,
      type: 'bot',
      content: "Hi! How can I help you today?",
      timestamp: new Date().toISOString()
    },
    {
      id: 2,
      type: 'bot',
      content: "I am LexAI, your dedicated legal assistant. You can ask me about cybercrime, women safety, or paste a suspicious message for scam analysis.",
      timestamp: new Date().toISOString()
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [newsLoading, setNewsLoading] = useState(false);
  const [trackedLoading, setTrackedLoading] = useState(false);
  const [isListening, setIsListening] = useState(false);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const messagesEndRef = useRef(null);

  // API Configuration
  const API_BASE_URL = import.meta.env.VITE_API_URL || ''; 

  // --- Voice Configuration ---
  const recognitionRef = useRef(null);
  const synthesisRef = useRef(window.speechSynthesis);

  useEffect(() => {
    // Initialize Speech Recognition
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SpeechRecognition) {
      recognitionRef.current = new SpeechRecognition();
      recognitionRef.current.continuous = false;
      recognitionRef.current.interimResults = false;
      recognitionRef.current.lang = 'en-IN';

      recognitionRef.current.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        setInputMessage(transcript);
        setIsListening(false);
        // Automatically send the voice message
        setTimeout(() => handleSendMessage(transcript), 500);
      };

      recognitionRef.current.onerror = (event) => {
        console.error("Speech recognition error:", event.error);
        setIsListening(false);
      };

      recognitionRef.current.onend = () => {
        setIsListening(false);
      };
    }
  }, []);

  const toggleListening = () => {
    if (isListening) {
      recognitionRef.current?.stop();
    } else {
      if (recognitionRef.current) {
        // Stop any current speech before listening
        synthesisRef.current.cancel();
        setIsSpeaking(false);
        
        recognitionRef.current.start();
        setIsListening(true);
      } else {
        alert("Speech recognition is not supported in this browser.");
      }
    }
  };

  const speak = (text) => {
    if (!synthesisRef.current) return;
    
    // Stop current speech
    synthesisRef.current.cancel();
    
    // Create utterance
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.onstart = () => setIsSpeaking(true);
    utterance.onend = () => setIsSpeaking(false);
    utterance.onerror = () => setIsSpeaking(false);
    
    synthesisRef.current.speak(utterance);
  };

  // --- Core Logic ---

  useEffect(() => {
    fetchNews();
    fetchTrackedNews();
  }, []);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const fetchNews = async () => {
    setNewsLoading(true);
    try {
      const response = await axios.get(`${API_BASE_URL}/get-news`);
      if (response.data.news) {
        setNews(response.data.news);
      }
    } catch (error) {
      console.error('Error fetching news:', error);
      setNews([{
        title: "Backend Connection Issue",
        description: "Unable to connect to the backend server. Please make sure your Flask server is running.",
        url: "#",
        source: "System"
      }]);
    } finally {
      setNewsLoading(false);
    }
  };

  const fetchTrackedNews = async () => {
    setTrackedLoading(true);
    try {
      const response = await axios.get(`${API_BASE_URL}/tracked`);
      if (response.data.tracked_news) {
        setTrackedNews(response.data.tracked_news);
      }
    } catch (error) {
      console.error('Error fetching tracked news:', error);
      setTrackedNews([]);
    } finally {
      setTrackedLoading(false);
    }
  };

  const handleTrackNews = async (newsItem) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/track`, {
        title: newsItem.title,
        url: newsItem.url,
        description: newsItem.description,
        content: newsItem.content,
        source: newsItem.source,
        category: newsItem.location || 'General'
      });
      
      alert(response.data.message || '✅ News tracked successfully!');
      fetchTrackedNews();
    } catch (error) {
      console.error('Error tracking news:', error);
      const errorMsg = error.response?.data?.message || 'Failed to track news. Please try again.';
      alert(`❌ ${errorMsg}`);
    }
  };

  const handleUntrackNews = async (url) => {
    if (!window.confirm("Are you sure you want to remove this item from your watchlist?")) return;
    
    try {
      await axios.delete(`${API_BASE_URL}/untrack`, { data: { url } });
      alert('✅ Removed from watchlist.');
      fetchTrackedNews();
    } catch (error) {
      console.error('Error untracking news:', error);
      alert('❌ Failed to remove news.');
    }
  };

  const handleSendMessage = async (textOverride = null) => {
    const textToSend = textOverride || inputMessage;
    if (!textToSend.trim()) return;

    const userMessage = {
      id: messages.length + 1,
      type: 'user',
      content: textToSend,
      timestamp: new Date().toISOString()
    };
    
    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setLoading(true);

    try {
      const response = await axios.post(`${API_BASE_URL}/chat`, {
        message: textToSend,
        context: messages.slice(-5).map(m => ({
          type: m.type === 'bot' ? 'assistant' : 'user',
          content: m.content
        }))
      });

      const botReply = response.data.reply || "I'm processing your request.";
      const botMessage = {
        id: messages.length + 2,
        type: 'bot',
        content: botReply,
        timestamp: new Date().toISOString()
      };
      
      setMessages(prev => [...prev, botMessage]);
      
      // Auto-speak the first paragraph of the bot response
      const firstPara = botReply.split('\n')[0].replace(/[🔍⚖️📘🚨🛠️💬]/g, '');
      speak(firstPara);

    } catch (error) {
      console.error('Error sending message:', error);
      const errorDetail = error.response?.data?.reply || error.message || "Unknown error";
      setMessages(prev => [...prev, {
        id: Date.now(),
        type: 'bot',
        content: `I'm having trouble connecting to my brain. Details: ${errorDetail}. Please ensure your Flask backend is running on port 5000.`,
        timestamp: new Date().toISOString()
      }]);
    } finally {
      setLoading(false);
    }
  };



  // Helper to render structured responses
  const renderContent = (content) => {
    if (!content.includes('🔍')) return <p>{content}</p>;

    const sections = content.split('\n\n');
    return (
      <div className="structured-response">
        {sections.map((section, idx) => {
          if (section.startsWith('🔍')) return <div key={idx} className="legal-box"><div className="legal-section-title"><Search size={14} style={{marginRight: '6px'}} /> Analysis</div>{section.replace('🔍 Problem Identified:', '')}</div>;
          if (section.startsWith('⚖️')) return <div key={idx} className="legal-box"><div className="legal-section-title"><Gavel size={14} style={{marginRight: '6px'}} /> Law</div>{section.replace('⚖️ Applicable Law:', '')}</div>;
          if (section.startsWith('📘')) return <div key={idx} className="legal-box"><div className="legal-section-title"><BookOpen size={14} style={{marginRight: '6px'}} /> Explanation</div>{section.replace('📘 Explanation:', '')}</div>;
          if (section.startsWith('🚨')) return <div key={idx} className="legal-box"><div className="legal-section-title"><AlertOctagon size={14} style={{marginRight: '6px'}} /> Punishment</div>{section.replace('🚨 Punishment:', '')}</div>;
          if (section.startsWith('🛠️')) return <div key={idx} className="legal-box"><div className="legal-section-title"><Scale size={14} style={{marginRight: '6px'}} /> Steps</div>{section.replace('🛠️ What You Should Do:', '')}</div>;
          if (section.startsWith('💬')) return <div key={idx} className="legal-box"><div className="legal-section-title"><Handshake size={14} style={{marginRight: '6px'}} /> Message</div>{section.replace('💬 Support Message:', '')}</div>;
          return <p key={idx}>{section}</p>;
        })}
      </div>
    );
  };



  return (
    <div className="app">
      {/* Sidebar */}
      <div className="sidebar">
        <div className="logo">
          <span className="logo-icon"><Scale size={28} /></span>
          <h2>LexAI</h2>
        </div>
        <nav className="nav-menu">
          <button className={`nav-item ${activeTab === 'chat' ? 'active' : ''}`} onClick={() => setActiveTab('chat')}>
            <span className="nav-icon"><MessageSquare size={18} /></span>
            <span>Secure Chat</span>
          </button>
          <button className={`nav-item ${activeTab === 'news' ? 'active' : ''}`} onClick={() => setActiveTab('news')}>
            <span className="nav-icon"><Newspaper size={18} /></span>
            <span>Legal News</span>
          </button>
          <button className={`nav-item ${activeTab === 'tracked' ? 'active' : ''}`} onClick={() => setActiveTab('tracked')}>
            <span className="nav-icon"><Star size={18} /></span>
            <span>Watchlist</span>
          </button>
          <button className={`nav-item ${activeTab === 'summary' ? 'active' : ''}`} onClick={() => setActiveTab('summary')}>
            <span className="nav-icon"><LayoutDashboard size={18} /></span>
            <span>Dashboard</span>
          </button>
        </nav>
      </div>

      {/* Main Content */}
      <div className="main-content">
        {activeTab === 'chat' && (
          <div className="chat-container">
            <div className="chat-header">
              <h1>Legal Intelligence</h1>
              <p>AI-driven legal guidance for the digital age</p>
            </div>



            <div className="chat-messages">
              {messages.map(message => (
                <div key={message.id} className={`message ${message.type}`}>
                  <div className="message-avatar">{message.type === 'bot' ? <Bot size={20} /> : <User size={20} />}</div>
                  <div className="message-content">
                    {renderContent(message.content)}
                    <span className="message-time">{new Date(message.timestamp).toLocaleTimeString()}</span>
                  </div>
                </div>
              ))}
              {loading && (
                <div className="message bot">
                  <div className="message-avatar"><Bot size={20} /></div>
                  <div className="message-content"><div className="typing-indicator"><span></span><span></span><span></span></div></div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>

            <div className="chat-input-area">
              <button className={`voice-btn ${isListening ? 'active' : ''}`} onClick={toggleListening} title="Voice Input"><Mic size={24} /></button>
              <div className="input-wrapper">
                <input
                  type="text"
                  value={inputMessage}
                  onChange={(e) => setInputMessage(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
                  placeholder="Ask a legal question or check a scam message..."
                  disabled={loading}
                />
                <button className="send-btn" onClick={() => handleSendMessage()} disabled={loading}><Send size={18} /></button>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'news' && (
          <div className="news-container">
            <h1>Latest Legal Updates</h1>
            {newsLoading ? <p>Loading news...</p> : (
              <div className="news-grid">
                {news.map((item, idx) => {
                  const isTracked = trackedNews.some(t => t.url === item.url);
                  return (
                    <div key={idx} className="news-card">
                      <h3>{item.title}</h3>
                      <p className="news-description">{item.description}</p>
                      <div className="news-footer">
                        <button 
                          className="track-btn" 
                          onClick={() => handleTrackNews(item)} 
                          disabled={isTracked}
                          style={{
                            display: 'flex', 
                            alignItems: 'center', 
                            gap: '6px', 
                            background: 'transparent', 
                            border: 'none', 
                            color: isTracked ? 'var(--text-secondary)' : 'var(--accent-blue)', 
                            cursor: isTracked ? 'default' : 'pointer', 
                            fontWeight: 600,
                            opacity: isTracked ? 0.6 : 1
                          }}
                        >
                          <Star size={16} fill={isTracked ? "currentColor" : "none"} /> 
                          {isTracked ? 'Tracked' : 'Track'}
                        </button>
                        <a href={item.url} target="_blank" rel="noopener noreferrer" className="read-more" style={{display: 'flex', alignItems: 'center', gap: '6px', textDecoration: 'none', color: 'var(--text-secondary)', fontSize: '0.9rem'}}>Full Article <ExternalLink size={14} /></a>
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        )}

        {/* Tracked Items Tab */}
        {activeTab === 'tracked' && (
          <div className="tracked-container">
            <h1>Your Watchlist</h1>
            <p>Monitored legal cases and news articles</p>
            {trackedLoading ? <p>Loading...</p> : (
              <div className="tracked-list" style={{display: 'flex', flexDirection: 'column', gap: '1rem', marginTop: '2rem'}}>
                {trackedNews.map((item, idx) => (
                  <div key={idx} className="news-card" style={{flexDirection: 'row', gap: '2rem', display: 'flex'}}>
                    <div style={{flex: 1}}>
                      <h3>{item.title}</h3>
                      <p className="news-description">{item.description}</p>
                    </div>
                    <button className="read-more" style={{color: '#ff4d4d', background: 'transparent', border: 'none', cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '4px'}} onClick={() => handleUntrackNews(item.url)}><Trash2 size={16} /> Remove</button>
                  </div>
                ))}
                {trackedNews.length === 0 && <p>No items tracked yet.</p>}
              </div>
            )}
          </div>
        )}

        {/* Summary Tab */}
        {activeTab === 'summary' && (
          <div className="summary-container">
            <h1>Dashboard</h1>
            <div className="task-cards" style={{marginTop: '2rem'}}>
              <div className="task-card">
                <div className="task-icon" style={{backgroundColor: 'rgba(0, 102, 255, 0.1)', color: 'var(--accent-blue)'}}><Star size={24} /></div>
                <h3>Watchlist Items</h3>
                <p style={{fontSize: '2rem', fontWeight: 800, color: 'var(--accent-blue)', marginTop: '0.5rem'}}>{trackedNews.length}</p>
              </div>
              <div className="task-card">
                <div className="task-icon" style={{backgroundColor: 'rgba(123, 104, 238, 0.1)', color: '#7B68EE'}}><MessageSquare size={24} /></div>
                <h3>Consultations</h3>
                <p style={{fontSize: '2rem', fontWeight: 800, color: '#7B68EE', marginTop: '0.5rem'}}>{messages.filter(m => m.type === 'user').length}</p>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default App;

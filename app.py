from flask import Flask, render_template, request, jsonify
import sqlite3
import random

app = Flask(__name__)

# Knowledge Base & Intent Matching Engine
KNOWLEDGE_BASE = {
    "greetings": {
        "patterns": ["hello", "hi", "hey", "good morning", "good evening", "greetings"],
        "responses": [
            "Hello! How can I assist you with your projects today?",
            "Hi there! What questions can I answer for you?",
            "Hey! Ready to dive into some tech or project insights?"
        ]
    },
    "help": {
        "patterns": ["help", "support", "what can you do", "features", "capabilities"],
        "responses": [
            "I am your AI Knowledge Assistant! I can help answer technical queries, explain concepts, and log session data."
        ]
    },
    "tech": {
        "patterns": ["python", "flask", "code", "programming", "developer", "glassmorphism", "ui"],
        "responses": [
            "Python combined with Flask enables lightweight, high-performance web backends and seamless API integrations!",
            "Glassmorphism UI utilizes backdrop blurs and semi-transparent layers to create depth and modern visual flair."
        ]
    },
    "farewell": {
        "patterns": ["bye", "goodbye", "see you", "exit", "quit"],
        "responses": [
            "Goodbye! Have a productive coding session ahead!",
            "See you later! Feel free to pop back in whenever you need assistance."
        ]
    }
}

DEFAULT_RESPONSES = [
    "That's an interesting query! I'm constantly expanding my knowledge base. Try asking about 'Python', 'UI', or type 'help'.",
    "I don't have a direct answer for that yet. Could you rephrase or ask something about web application features?"
]

def get_bot_response(user_input):
    clean_text = user_input.lower().strip()
    
    for intent, data in KNOWLEDGE_BASE.items():
        for pattern in data["patterns"]:
            if pattern in clean_text:
                return random.choice(data["responses"])
                
    return random.choice(DEFAULT_RESPONSES)

def log_interaction(user_msg, bot_msg):
    try:
        conn = sqlite3.connect('chat_history.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO logs (user_message, bot_response) VALUES (?, ?)', (user_msg, bot_msg))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Database logging error: {e}")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json or {}
    user_message = data.get("message", "").strip()
    
    if not user_message:
        return jsonify({"response": "Please enter a valid message."})
        
    bot_reply = get_bot_response(user_message)
    log_interaction(user_message, bot_reply)
    
    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    from db import init_db
    init_db()
    print("🚀 Starting AI Assistant Backend Server on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
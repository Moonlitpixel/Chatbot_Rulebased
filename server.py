from flask import Flask, request, jsonify, send_from_directory
from chatbot_logic import get_answer
import os

app = Flask(__name__)

# Serve index.html
@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

# Serve JS and CSS files
@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('.', filename)

# Chatbot route
@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_input = data.get('message', '')
    lang = data.get('lang', 'en')
    answer = get_answer(user_input, lang)
    return jsonify({'answer': answer})

if __name__ == "__main__":
    app.run(debug=True)

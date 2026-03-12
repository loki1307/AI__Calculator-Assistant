import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# IMPORTANT: Insert your actual Gemini API key here
API_KEY = os.environ.get("AIzaSyDErQePORMrJwqEYeHXGshbWl0TJ3q1zlg")
model = genai.GenerativeModel('gemini-2.5-flash')

# This serves your HTML page
@app.route('/')
def index():
    return render_template('index.html')

# This handles the math questions from the user
@app.route('/ask', methods=['POST'])
def ask():
    user_input = request.json.get('question')
    prompt = f"You are an expert mathematical calculator. Solve the following: {user_input}. Show a brief step-by-step breakdown."
    
    try:
        response = model.generate_content(prompt)
        return jsonify({"answer": response.text})
    except Exception as e:
        return jsonify({"answer": f"Error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
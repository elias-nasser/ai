# main.py (for GitHub deployment)
import json
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# This is a simplified version for GitHub Pages
# For full functionality, you'll need to deploy to a proper hosting service

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        if not data or 'message' not in data:
            return jsonify({'error': 'Message is required'}), 400
        
        message = data['message'].strip()
        if not message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # This is a mock response - replace with your actual chatbot logic
        response = {
            'response': f"I received your message: '{message}'. This is a mock response.",
            'corrected_query': None
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run()
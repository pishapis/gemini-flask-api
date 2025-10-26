import os
import re
from flask import Flask, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

api_key = os.environ.get("GEMINI_API_KEY") 

genai.configure(api_key=api_key)

generation_config = {
    "temperature": 0.9,
    "top_p": 1,
    "top_k": 1,
    "max_output_tokens": 2048,
}

safety_settings = [
    {
        "category": "HARM_CATEGORY_HARASSMENT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "category": "HARM_CATEGORY_HATE_SPEECH",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
]

model_name = "gemini-2.5-flash" 

model = genai.GenerativeModel(model_name=model_name,
                              generation_config=generation_config,
                              safety_settings=safety_settings)

def prettify_response(response):
    """
      Converts simple Markdown formatting (**) and newlines (\n) to HTML.
      This is intended to help web clients display text with basic formatting.
    """
    response = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', response)

    response = response.replace('\n', '<br>')
    
    return response

@app.route('/')
def index():
    """Endpoint to check service status."""
    return jsonify({"status": "SUCCESS", "message": "Gemini Flask Service is up and running."}), 200

@app.route('/generate', methods=['POST'])
def generate_response():
    """Endpoint to generate responses from Gemini models."""
    try:
        request_data = request.get_json()
        
        if not request_data or 'text' not in request_data:
            return jsonify({"error": "Missing 'text' key in JSON request body"}), 400
        
        text = request_data['text']
        
        response = model.generate_content(text)
        
        generated_text = response.text
        
        prettified_text = prettify_response(generated_text)

        return jsonify({
            'raw_response': generated_text, 
            'prettified_response': prettified_text,
            'model_used': model_name
        }), 200

    except Exception as e:
        return jsonify({"error": f"An internal server error occurred: {e}"}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')

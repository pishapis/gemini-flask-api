# Gemini Flask API Service

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A Flask-based REST API service that integrates with Google's Gemini AI models to generate text responses.

![Demo Screenshot](docs/bg1.png)

## Features

- REST API endpoint for text generation using Gemini AI
- Markdown to HTML conversion for formatted responses
- Configurable safety settings
- Health check endpoint
- Error handling and validation

## Prerequisites

- Python 3.7+
- Google Gemini API key

## Installation

1. Clone the repository:
```bash
git clone https://github.com/pishapis/gemini-flask-api.git
cd gemini-flask-api
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install flask google-generativeai
```

4. Set up your API key:
```bash
export GEMINI_API_KEY="your-api-key-here"  # On Windows: set GEMINI_API_KEY=your-api-key-here
```

Alternatively, create a `.env` file (not tracked in git):
```
GEMINI_API_KEY=your-api-key-here
```

## Usage

### Starting the Server

```bash
python app.py
```

The service will start on `http://0.0.0.0:5000`

### API Endpoints

#### Health Check
```bash
GET /
```

Response:
```json
{
  "status": "SUCCESS",
  "message": "Gemini Flask Service is up and running."
}
```

#### Generate Text
```bash
POST /generate
Content-Type: application/json

{
  "text": "Your prompt here"
}
```

Response:
```json
{
  "raw_response": "Generated text with markdown...",
  "prettified_response": "Generated text with HTML formatting...",
  "model_used": "gemini-2.5-flash"
}
```

### Example Request

Using `curl`:
```bash
curl -X POST http://localhost:5000/generate \
  -H "Content-Type: application/json" \
  -d '{"text": "Explain quantum computing in simple terms"}'
```

Using Python `requests`:
```python
import requests

response = requests.post(
    'http://localhost:5000/generate',
    json={'text': 'Explain quantum computing in simple terms'}
)

print(response.json())
```

## Configuration

### Model Settings

The service uses `gemini-2.5-flash` with the following configuration:
- Temperature: 0.9
- Top P: 1
- Top K: 1
- Max Output Tokens: 2048

### Safety Settings

Content filtering is enabled for:
- Harassment
- Hate speech
- Sexually explicit content
- Dangerous content

Threshold: `BLOCK_MEDIUM_AND_ABOVE`

## Response Formatting

The service provides two response formats:
- `raw_response`: Original text with markdown formatting
- `prettified_response`: HTML-formatted text with `<strong>` tags and `<br>` line breaks

## Error Handling

The API returns appropriate HTTP status codes:
- `200`: Success
- `400`: Bad request (missing or invalid data)
- `500`: Internal server error

## Security Notes

- Never commit your API key to version control
- Use environment variables for sensitive data
- Consider adding authentication for production use
- Review and adjust safety settings based on your use case

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Commit your changes**
   ```bash
   git commit -m "Add your feature description"
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/your-feature-name
   ```
5. **Open a Pull Request**

## Support

For issues or questions, please [create an issue](https://github.com/pishapis/gemini-flask-api) on GitHub.

**⭐ If you find this project useful, please consider giving it a star on GitHub!**

Made with ❤️ pishapis
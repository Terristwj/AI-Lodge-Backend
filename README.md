# ChatGPT API Backend

A simple FastAPI backend that provides a ChatGPT API endpoint.

## Features

-   Simple POST endpoint to send messages to ChatGPT
-   Configurable OpenAI model, max tokens, and temperature
-   Environment-based configuration
-   Health check endpoint

## Setup

### Windows Setup

1. Create and activate virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file from the example:

```bash
copy .env.example .env
```

4. Add your OpenAI API key to the `.env` file:

```
OPENAI_API_KEY=your_actual_openai_api_key_here
```

5. Run the server:

```bash
uvicorn main:app --reload
```

## API Endpoints

### POST /api/chat

Send a message to ChatGPT and get a response.

**Request Body:**

```json
{
    "message": "Hello, how are you?",
    "model": "gpt-3.5-turbo", // optional
    "max_tokens": 1000, // optional
    "temperature": 0.7 // optional
}
```

**Response:**

```json
{
    "response": "Hello! I'm doing well, thank you for asking. How can I help you today?",
    "model": "gpt-3.5-turbo",
    "usage": {
        "completion_tokens": 37,
        "prompt_tokens": 13,
        "total_tokens": 50,
        "completion_tokens_details": {
            "accepted_prediction_tokens": 0,
            "audio_tokens": 0,
            "reasoning_tokens": 0,
            "rejected_prediction_tokens": 0
        },
        "prompt_tokens_details": {
            "audio_tokens": 0,
            "cached_tokens": 0
        }
    }
}
```

### GET /api/health

Health check endpoint.

**Response:**

```json
{
    "status": "healthy"
}
```

### GET /

Root endpoint.

**Response:**

```json
{
    "message": "Hello, FastAPI!"
}
```

## Configuration

You can configure the following environment variables in your `.env` file:

-   `OPENAI_API_KEY`: Your OpenAI API key (required)
-   `OPENAI_MODEL`: Default model to use (default: gpt-3.5-turbo)
-   `MAX_TOKENS`: Default max tokens (default: 1000)
-   `TEMPERATURE`: Default temperature (default: 0.7)
-   `ALLOWED_ORIGINS`: Comma-separated list of allowed CORS origins (default: http://localhost:3000,http://127.0.0.1:3000)

## Example Usage

```bash
curl -X POST "http://localhost:8000/api/chat" \
     -H "Content-Type: application/json" \
     -d '{"message": "What is the capital of France?"}'
```

Or using PowerShell:

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/chat" -Method Post -ContentType "application/json" -Body '{"message": "What is the capital of France?"}'
```

## Development

The server runs on `http://localhost:8000` by default. Visit `http://localhost:8000/docs` for the interactive API documentation.

import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
from typing import Optional

# Load environment variables
load_dotenv()

app = FastAPI(title="ChatGPT API", description="A simple ChatGPT API backend", version="1.0.0")

# Configure CORS
allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Pydantic models
class ChatRequest(BaseModel):
    message: str
    model: Optional[str] = None
    max_tokens: Optional[int] = None
    temperature: Optional[float] = None

class ChatResponse(BaseModel):
    response: str
    model: str
    usage: dict

@app.get("/")
async def root():
    return {"message": "Hello, FastAPI!"}

@app.get("/api/health")
async def health():
    return {"status": "healthy"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat_with_gpt(request: ChatRequest):
    """
    Send a message to ChatGPT and get a response
    """
    try:
        # Set default values from environment or hardcoded defaults
        model = request.model or os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
        max_tokens = request.max_tokens or int(os.getenv("MAX_TOKENS", "1000"))
        temperature = request.temperature or float(os.getenv("TEMPERATURE", "0.7"))
        
        # Make the API call to OpenAI
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": request.message}
            ],
            max_tokens=max_tokens,
            temperature=temperature
        )
        
        # Extract the response
        chat_response = response.choices[0].message.content
        
        return ChatResponse(
            response=chat_response,
            model=model,
            usage=response.usage.model_dump()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error communicating with OpenAI: {str(e)}")


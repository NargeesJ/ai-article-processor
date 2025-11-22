from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, HttpUrl
import httpx
import uuid
from datetime import datetime

app = FastAPI(title="AI Article Processor API")

# CORS middleware to allow frontend to communicate
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration
N8N_WEBHOOK_URL = "https://nargees40.app.n8n.cloud/webhook/article-processor"  

class ArticleRequest(BaseModel):
    email: EmailStr
    article_url: HttpUrl

class ArticleResponse(BaseModel):
    session_id: str
    status: str
    message: str

@app.get("/")
async def root():
    return {
        "message": "AI Article Processor API",
        "status": "running",
        "endpoints": {
            "/process-article": "POST - Submit an article for processing"
        }
    }

@app.post("/process-article", response_model=ArticleResponse)
async def process_article(request: ArticleRequest):
    """
    Endpoint to receive article processing requests from frontend.
    Generates a session ID and forwards data to n8n webhook.
    """
    try:
        # Generate unique session ID
        session_id = f"session_{uuid.uuid4().hex[:12]}_{int(datetime.now().timestamp())}"
        
        # Prepare payload for n8n
        payload = {
            "email": str(request.email),
            "article_url": str(request.article_url),
            "session_id": session_id
        }
        
        # Send to n8n webhook
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                N8N_WEBHOOK_URL,
                json=payload
            )
            
            if response.status_code not in [200, 201]:
                raise HTTPException(
                    status_code=500,
                    detail="Failed to process article. Please try again."
                )
        
        return ArticleResponse(
            session_id=session_id,
            status="success",
            message="Article submitted for processing. You will receive an email shortly."
        )
        
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Request timeout. Please try again."
        )
    except httpx.RequestError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error connecting to processing service: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An unexpected error occurred: {str(e)}"
        )

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
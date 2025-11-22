# AI Article Processor - FastAPI Backend

A FastAPI backend service that receives article processing requests from a frontend application and forwards them to an n8n workflow for AI-powered summarization and insights extraction.

## 🎯 Features

- **RESTful API** for article processing requests
- **Session ID generation** for tracking requests
- **n8n webhook integration** for workflow orchestration
- **CORS enabled** for frontend communication
- **Health check endpoint** for monitoring
- **Async operations** for better performance
- **Input validation** with Pydantic
- **Error handling** with detailed responses

---

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- n8n instance (cloud or self-hosted)
- Active n8n webhook URL

---

## 🚀 Installation

### Clone or Create Project Directory

```bash
mkdir ai-article-processor
cd ai-article-processor
```

### Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration

### Update n8n Webhook URL

In `main.py`, replace the placeholder with your actual n8n webhook URL:

```python
N8N_WEBHOOK_URL = "Your webhook url"
```

To get your webhook URL:
1. Open your n8n workflow
2. Click on the Webhook node
3. Copy the "Production URL"
4. Paste it in the configuration

### CORS Configuration (Optional)

For production, specify your frontend URL instead of `"*"`:

```python
allow_origins=["http://localhost:3000", "https://your-frontend.com"]
```

---

## 🏃 Running the Application

### Development Mode (with auto-reload)

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Using Python directly

```bash
python main.py
```

The server will start at: **http://localhost:8000**

---

## 📡 API Endpoints

### 1. Root Endpoint

**GET** `/`

Returns API information and available endpoints.

**Response:**
```json
{
  "message": "AI Article Processor API",
  "status": "running",
  "endpoints": {
    "/process-article": "POST - Submit an article for processing"
  }
}
```

---

### 2. Process Article

**POST** `/process-article`

Submits an article for AI processing.

**Request Body:**
```json
{
  "email": "user@example.com",
  "article_url": "https://example.com/article"
}
```

**Success Response (200):**
```json
{
  "session_id": "session_abc123def456_1700000000",
  "status": "success",
  "message": "Article submitted for processing. You will receive an email shortly."
}
```

**Error Responses:**

- **422 Unprocessable Entity** - Invalid email or URL format
- **500 Internal Server Error** - n8n webhook failure
- **504 Gateway Timeout** - Request timeout

---

### 3. Health Check

**GET** `/health`

Checks if the API is running.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-11-20T12:30:00.000000"
}
```

---

## 🧪 Testing the API

### Using cURL

```bash
curl -X POST http://localhost:8000/process-article \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "article_url": "https://www.bbc.com/news/technology"
  }'
```

### Using Python requests

```python
import requests

response = requests.post(
    "http://localhost:8000/process-article",
    json={
        "email": "test@example.com",
        "article_url": "https://www.bbc.com/news/technology"
    }
)

print(response.json())
```

### Using FastAPI Interactive Docs

Visit: **http://localhost:8000/docs**

This provides an interactive Swagger UI where you can test all endpoints directly in your browser.

---


## 🔧 Request Flow

```
1. Frontend sends POST request
   ↓
2. FastAPI receives and validates data
   ↓
3. Generate unique session_id
   ↓
4. Forward to n8n webhook
   ↓
5. n8n processes article (summarize + insights)
   ↓
6. n8n sends email to user
   ↓
7. FastAPI returns success response
```

---

## 🛡️ Input Validation

The API uses Pydantic for automatic validation:

### Email Validation
- Must be valid email format
- Example: `user@example.com` ✅
- Invalid: `invalid-email` ❌

### URL Validation
- Must be valid HTTP/HTTPS URL
- Must include protocol
- Example: `https://example.com/article` ✅
- Invalid: `example.com` ❌

---

## ⚠️ Error Handling

The API handles various error scenarios:

| Error | Status Code | Description |
|-------|-------------|-------------|
| Invalid input | 422 | Email or URL format incorrect |
| Webhook failure | 500 | n8n webhook not responding |
| Timeout | 504 | Request took too long (>30s) |
| Server error | 500 | Unexpected error occurred |

---


### Health Monitoring

Set up automated health checks:
```bash
*/5 * * * * curl http://localhost:8000/health
```

---

## 🐛 Troubleshooting

### Port already in use
```bash
# Kill process on port 8000
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Module not found
```bash
pip install -r requirements.txt
```

### n8n webhook not responding
- Verify webhook URL is correct
- Check n8n workflow is activated
- Test webhook directly with curl

### CORS errors
- Check frontend URL is in `allow_origins`
- Verify headers are correct
- Check browser console for details

---


## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

---



## ✅ Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] n8n webhook URL configured
- [ ] Server running on port 8000
- [ ] Test request successful
- [ ] Frontend connected
- [ ] Email delivery working

---

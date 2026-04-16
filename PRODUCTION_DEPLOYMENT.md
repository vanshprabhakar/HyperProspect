# Production Deployment Guide

## 🎯 System Overview

This is now a **production-ready system** with:
- ✅ Real website scraping (BeautifulSoup + httpx)
- ✅ Real news data (Google News RSS)
- ✅ Real AI analysis (AWS Bedrock Claude 3 Sonnet)
- ✅ Signal detection from news
- ✅ Industry classification
- ✅ No mock data
- ✅ Proper error handling
- ✅ Caching (10 min TTL)
- ✅ Async/parallel data fetching
- ✅ Structured logging

---

## 📦 Backend Setup

### 1. Install Dependencies

```bash
cd backend
pip3 install -r requirements.txt
```

Installs:
- Flask + CORS (API)
- httpx (async HTTP)
- BeautifulSoup4 (HTML parsing)
- feedparser (RSS parsing)
- boto3 (AWS Bedrock)

### 2. Configure AWS Bedrock

```bash
# Copy environment template
cp .env.example .env

# Edit .env
nano .env
```

Required AWS setup:
```bash
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
```

**How to get AWS credentials:**
1. Go to AWS Console → IAM
2. Create new user with Bedrock access
3. Enable Claude 3 Sonnet in Bedrock console
4. Copy access keys

### 3. Start Backend

```bash
cd backend
python3 api.py
```

Server runs on: **http://localhost:5001**

---

## 🎨 Frontend Setup

### 1. Create Environment File

```bash
# In project root
echo "VITE_API_URL=http://localhost:5001" > .env
echo "VITE_API_KEY=dev-key-123" >> .env
```

### 2. Install & Run

```bash
npm install
npm run dev
```

Frontend runs on: **http://localhost:3000**

---

## 🧪 Testing the System

### Test Backend API

```bash
curl -X POST http://localhost:5001/api/analyze \
  -H "Content-Type: application/json" \
  -H "X-API-Key: dev-key-123" \
  -d '{
    "company_name": "Razorpay",
    "website": "https://razorpay.com"
  }'
```

### Expected Response

```json
{
  "status": "success",
  "data": {
    "company_name": "Razorpay",
    "industry": "fintech",
    "website_content": "... extracted text ...",
    "news_articles": [
      {
        "title": "Razorpay announces...",
        "summary": "...",
        "published": "...",
        "source": "Google News",
        "link": "..."
      }
    ],
    "signals": [
      {
        "type": "funding",
        "confidence": 0.9,
        "description": "Raised $100M Series E",
        "source": "News: Economic Times"
      }
    ],
    "ai_analysis": {
      "industry": "fintech",
      "summary": "Razorpay is a leading payment gateway...",
      "pain_points": ["Compliance overhead", "KYC automation"],
      "opportunity": "They need automated verification...",
      "contact_recommendation": "VP Compliance",
      "opening_line": "I noticed Razorpay's...",
      "deal_potential": "$15-30K"
    },
    "timestamp": "2026-04-16T...",
    "errors": []
  }
}
```

---

## 🔧 How It Works

### Data Flow

```
User Input (company + website)
    ↓
Backend API (/api/analyze)
    ↓
Analysis Service
    ├── Website Scraper → Extract clean text
    ├── News Fetcher → Google News RSS
    └── (parallel fetch)
    ↓
Signal Detector → Parse news for signals
    ↓
AWS Bedrock (Claude 3) → AI analysis
    ↓
Return structured JSON
```

### Real Data Sources

**Website Scraping:**
- Uses httpx to fetch HTML
- BeautifulSoup extracts text
- Removes nav/footer/scripts
- Limits to 5000 chars

**News Data:**
- Google News RSS: `https://news.google.com/rss/search?q={company}`
- Fetches top 7 articles
- Extracts title + summary
- No API key needed (public RSS)

**AI Analysis (Bedrock):**
- Model: `anthropic.claude-3-sonnet-20240229-v1:0`
- Input: website + news + signals
- Output: JSON with industry, pain points, opportunity
- Fallback: If Bedrock fails, returns placeholder

**Signal Detection:**
- Regex patterns on news text
- Types: funding, hiring, expansion, risk
- Confidence scoring
- Deduplication

---

## ⚡ Performance

- **Parallel fetching**: Website + news simultaneously
- **Target response time**: <10 seconds
- **Caching**: 10-minute TTL per company
- **Async operations**: httpx async client
- **Timeout handling**: 10s per request

---

## 🛡️ Error Handling

**Graceful Degradation:**
- If website fails → continue with news
- If news fails → continue with website
- If both fail → return partial analysis
- If Bedrock fails → fallback analysis

**Status Codes:**
- `success` - All data sources worked
- `partial` - Some sources failed but got results
- `error` - Complete failure

---

## 🔐 Security

**Environment Variables:**
- Never commit `.env`
- AWS credentials in environment only
- API key for frontend auth

**Input Validation:**
- Company name required
- Website URL validated
- Sanitized for SQL injection (not applicable here, but practice)

---

## 📊 Sample Request/Response

### Request

```bash
POST /api/analyze
{
  "company_name": "Razorpay",
  "website": "https://razorpay.com"
}
```

### Response (Success)

```json
{
  "status": "success",
  "data": {
    "company_name": "Razorpay",
    "industry": "fintech",
    "news_articles": [...],
    "signals": [...],
    "ai_analysis": {
      "summary": "...",
      "pain_points": [...],
      "opening_line": "..."
    }
  },
  "meta": {
    "timestamp": "2026-04-16T22:30:00",
    "company": "Razorpay"
  }
}
```

---

## 🚀 Production Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5001 --timeout 30 api:app
```

### Docker

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5001", "api:app"]
```

---

## 🐛 Troubleshooting

**AWS Bedrock not working?**
- Check credentials in `.env`
- Ensure Bedrock enabled in console
- Verify Claude 3 Sonnet access

**News not fetching?**
- Check internet connection
- Google News RSS may rate limit
- Try different company name

**Website scraping fails?**
- Some sites block scrapers
- Check robots.txt compliance
- Website may be down

**Slow responses?**
- First request is always slower (cold start)
- Cache warms up after first call
- Bedrock can take 5-10s

---

## 📝 Logs

Check logs for debugging:

```bash
# Backend logs
python3 api.py
# Shows: request start, fetch times, errors

# Example log:
# INFO - Starting analysis for Razorpay
# INFO - Fetching website: https://razorpay.com
# INFO - Found 5 news articles
# INFO - Detected 2 signals
# INFO - Calling Bedrock for Razorpay
# INFO - Analysis completed in 8.45s
```

---

## ✅ Production Checklist

- [ ] AWS Bedrock configured
- [ ] Environment variables set
- [ ] Backend running on port 5001
- [ ] Frontend running on port 3000
- [ ] Test with real company name
- [ ] Check logs for errors
- [ ] Verify cache working (2nd request faster)
- [ ] Test error handling (invalid company)

---

## 🎯 Next Steps

1. Test with multiple companies
2. Monitor Bedrock costs
3. Add rate limiting if needed
4. Set up monitoring/alerting
5. Deploy to production server

---

**System is production-ready with real data sources!** 🎉

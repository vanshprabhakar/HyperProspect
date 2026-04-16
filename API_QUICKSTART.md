# API Quick Start Guide

## Setup

### 1. Install Dependencies

```bash
# Install Flask and CORS support
pip3 install Flask==3.0.0 flask-cors==4.0.0

# Or install from requirements file
pip3 install -r requirements.txt
```

### 2. Start the API Server

```bash
python3 api_server.py
```

You should see:

```
================================================================================
🚀 Starting Compliance & Client Monitoring API Server
================================================================================

Endpoints:
  • GET  /                    - API info
  • GET  /health              - Health check
  • GET  /clients             - List all clients
  • GET  /clients/<name>      - Client details
  • GET  /compliance-updates  - Compliance changes
  • GET  /client-impact       - Integrated analysis
  • GET  /recommendations     - Upsell recommendations
  • GET  /stats               - System statistics

================================================================================
Server running at: http://localhost:5000
================================================================================
```

### 3. Test the API

**Option 1: Browser**
Open http://localhost:5000 in your browser

**Option 2: curl**
```bash
curl http://localhost:5000/health
```

**Option 3: Test Script**
```bash
./test_api_curl.sh
```

## Quick Examples

### Get All Clients
```bash
curl http://localhost:5000/clients | python3 -m json.tool
```

Output:
```json
{
  "success": true,
  "data": {
    "clients": [
      {
        "name": "Razorpay",
        "mrr": 15000,
        "services": ["OCR", "Face Match"],
        "industry": "fintech",
        "volume": "high",
        "compliance_issues": 2,
        "at_risk": true
      }
    ],
    "total": 7
  }
}
```

### Get Compliance Updates
```bash
curl http://localhost:5000/compliance-updates | python3 -m json.tool
```

Output:
```json
{
  "success": true,
  "data": {
    "changes": [
      {
        "change": "New RBI KYC rule",
        "industry": "fintech",
        "impact": "Stronger identity verification required"
      }
    ],
    "summary": {
      "total_changes": 4,
      "new_rules": 2,
      "updated_rules": 1
    }
  }
}
```

### Get Client Impact (Main Endpoint)
```bash
curl http://localhost:5000/client-impact | python3 -m json.tool
```

Output:
```json
{
  "success": true,
  "data": {
    "overview": {
      "total_clients": 7,
      "impacted_clients": 6,
      "compliance_changes": 4,
      "total_recommendations": 11,
      "potential_mrr_increase": "$61,500"
    },
    "compliance_updates": { ... },
    "client_impact": [ ... ],
    "high_priority_actions": [ ... ]
  }
}
```

## Filtering Examples

### Filter Clients by Industry
```bash
curl "http://localhost:5000/clients?industry=fintech"
```

### Get High Priority Recommendations
```bash
curl "http://localhost:5000/recommendations?priority=high"
```

### Get Critical Compliance Changes
```bash
curl "http://localhost:5000/compliance-updates?severity=critical"
```

## Integration with Frontend

### Fetch from React
```javascript
useEffect(() => {
  fetch('http://localhost:5000/client-impact')
    .then(res => res.json())
    .then(data => {
      setOverview(data.data.overview);
      setImpact(data.data.client_impact);
    });
}, []);
```

### Update Frontend API URL

In your React app, update the API URL in `src/utils/api.js`:

```javascript
const api = axios.create({
  baseURL: 'http://localhost:5000',  // Changed from port 8000
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});
```

## Available Endpoints

| Endpoint | Description | Example |
|----------|-------------|---------|
| `GET /` | API info | `curl http://localhost:5000/` |
| `GET /health` | Health check | `curl http://localhost:5000/health` |
| `GET /clients` | List clients | `curl http://localhost:5000/clients` |
| `GET /clients/<name>` | Client details | `curl http://localhost:5000/clients/Razorpay` |
| `GET /compliance-updates` | Compliance changes | `curl http://localhost:5000/compliance-updates` |
| `GET /client-impact` | **Main endpoint** | `curl http://localhost:5000/client-impact` |
| `GET /recommendations` | Recommendations | `curl http://localhost:5000/recommendations` |
| `GET /stats` | Statistics | `curl http://localhost:5000/stats` |

## Features

✅ **Fast responses** (<100ms average)  
✅ **Clean JSON structure**  
✅ **Response caching** (3-5 min)  
✅ **Error handling**  
✅ **CORS enabled**  
✅ **Query parameter filtering**  
✅ **Response time tracking**

## Testing

```bash
# Check if server is running
curl http://localhost:5000/health

# Run comprehensive tests
python3 test_api.py

# Quick curl tests
./test_api_curl.sh
```

## Troubleshooting

**Port already in use?**
```bash
# Check what's using port 5000
lsof -ti:5000

# Kill the process
lsof -ti:5000 | xargs kill -9

# Or use a different port
python3 api_server.py  # Edit port in script
```

**Flask not installed?**
```bash
pip3 install Flask flask-cors
```

**Import errors?**
```bash
# Make sure you're in the right directory
cd /Users/vansh/Desktop/Hackathon
python3 api_server.py
```

## Production Deployment

For production use:

```bash
# Install production server
pip3 install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api_server:app
```

## Next Steps

1. ✅ Start the API server
2. ✅ Test endpoints with curl
3. ✅ Update frontend to use localhost:5000
4. ✅ Test integration with React app
5. ✅ Add authentication if needed

---

**Ready to go!** 🚀

Start server: `python3 api_server.py`

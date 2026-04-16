# REST API Documentation

Compliance & Client Monitoring REST API

## Base URL

```
http://localhost:5000
```

## Quick Start

```bash
# Install dependencies
pip3 install -r requirements.txt

# Start server
python3 api_server.py

# Test endpoints
./test_api_curl.sh
```

## Endpoints Overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info and health check |
| GET | `/health` | Health status |
| GET | `/clients` | List all clients |
| GET | `/clients/<name>` | Get client details |
| GET | `/compliance-updates` | Get compliance changes |
| GET | `/client-impact` | **Main endpoint** - Integrated analysis |
| GET | `/recommendations` | Get upsell recommendations |
| GET | `/stats` | System statistics |

---

## 1. GET /clients

Returns list of all clients with their current status.

### Request

```bash
GET /clients
```

### Query Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `industry` | string | Filter by industry (fintech, insurance, etc.) |
| `volume` | string | Filter by volume (low, medium, high) |
| `min_mrr` | float | Minimum MRR threshold |

### Examples

```bash
# Get all clients
curl http://localhost:5000/clients

# Get fintech clients only
curl "http://localhost:5000/clients?industry=fintech"

# Get high-volume clients
curl "http://localhost:5000/clients?volume=high"

# Get clients with MRR > $10,000
curl "http://localhost:5000/clients?min_mrr=10000"
```

### Response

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
        "compliance_level": "standard",
        "compliance_issues": 2,
        "at_risk": true
      }
    ],
    "total": 7,
    "filters_applied": {
      "industry": null,
      "volume": null,
      "min_mrr": null
    }
  },
  "meta": {
    "timestamp": "2026-04-16T22:00:00.000000",
    "response_time_ms": 45.2
  }
}
```

---

## 2. GET /clients/<client_name>

Returns detailed information about a specific client.

### Request

```bash
GET /clients/<client_name>
```

### Examples

```bash
curl http://localhost:5000/clients/Razorpay
curl http://localhost:5000/clients/CRED
```

### Response

```json
{
  "success": true,
  "data": {
    "client": {
      "name": "Razorpay",
      "mrr": 15000,
      "services": ["OCR", "Face Match"],
      "industry": "fintech",
      "volume": "high",
      "compliance_level": "standard"
    },
    "compliance_impact": {
      "total_issues": 2,
      "issues": [
        {
          "client": "Razorpay",
          "rule": "RBI Enhanced KYC Guidelines 2024",
          "severity": "critical",
          "missing_services": ["Liveness"],
          "current_compliance": "standard",
          "description": "New KYC rules require stronger verification"
        }
      ]
    },
    "recommendations": {
      "total": 1,
      "items": [
        {
          "client": "Razorpay",
          "impact": "New KYC rules require stronger verification",
          "recommendation": "Add Liveness Detection",
          "estimated_mrr_increase": "$4,950",
          "priority": "high",
          "reasoning": "Client uses OCR but lacks liveness verification"
        }
      ],
      "potential_mrr_increase": "$4,950"
    }
  },
  "meta": {
    "timestamp": "2026-04-16T22:00:00.000000",
    "response_time_ms": 38.1
  }
}
```

---

## 3. GET /compliance-updates

Returns recent compliance rule changes.

### Request

```bash
GET /compliance-updates
```

### Query Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `industry` | string | Filter by industry |
| `type` | string | Filter by change type (new, updated, removed) |
| `severity` | string | Filter by severity (critical, high, medium, low) |

### Examples

```bash
# Get all compliance updates
curl http://localhost:5000/compliance-updates

# Get fintech-related updates
curl "http://localhost:5000/compliance-updates?industry=fintech"

# Get critical changes only
curl "http://localhost:5000/compliance-updates?severity=critical"

# Get new rules
curl "http://localhost:5000/compliance-updates?type=new"
```

### Response

```json
{
  "success": true,
  "data": {
    "changes": [
      {
        "change": "New RBI Enhanced KYC Guidelines 2024",
        "industry": "fintech",
        "impact": "Enhanced KYC rules requiring stronger verification including liveness detection",
        "type": "new",
        "severity": "critical",
        "effective_date": "2024-06-01",
        "previous_value": null
      }
    ],
    "summary": {
      "total_changes": 4,
      "new_rules": 2,
      "updated_rules": 1,
      "removed_rules": 1,
      "critical_changes": 2,
      "by_industry": {
        "fintech": 2,
        "insurance": 1,
        "investment": 1
      }
    },
    "filters_applied": {
      "industry": null,
      "type": null,
      "severity": null
    }
  },
  "meta": {
    "timestamp": "2026-04-16T22:00:00.000000",
    "cache_expires": 180,
    "response_time_ms": 52.3
  }
}
```

---

## 4. GET /client-impact ⭐

**Main endpoint** - Returns integrated analysis of compliance changes and client impact.

This combines both the compliance updater and client monitor systems.

### Request

```bash
GET /client-impact
```

### Examples

```bash
curl http://localhost:5000/client-impact
```

### Response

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
    "compliance_updates": {
      "new_rules": 2,
      "updated_rules": 1,
      "critical_changes": 2,
      "recent_changes": [
        {
          "change": "New RBI Enhanced KYC Guidelines 2024",
          "industry": "fintech",
          "impact": "Enhanced KYC rules requiring stronger verification",
          "severity": "critical",
          "effective_date": "2024-06-01"
        }
      ]
    },
    "client_impact": [
      {
        "client": "Razorpay",
        "compliance_issues": 2,
        "missing_services": ["Liveness"],
        "recommendations": [
          {
            "recommendation": "Add Liveness Detection",
            "priority": "high",
            "mrr_increase": "$4,950"
          }
        ],
        "potential_mrr_increase": "$4,950"
      }
    ],
    "high_priority_actions": [
      {
        "client": "Razorpay",
        "recommendation": "Add Liveness Detection",
        "impact": "New KYC rules require stronger verification",
        "priority": "high",
        "mrr_increase": "$4,950"
      }
    ]
  },
  "meta": {
    "timestamp": "2026-04-16T22:00:00.000000",
    "generated_by": "integrated_analysis",
    "response_time_ms": 68.7
  }
}
```

---

## 5. GET /recommendations

Returns upsell recommendations for all clients.

### Request

```bash
GET /recommendations
```

### Query Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `client` | string | Filter by client name |
| `priority` | string | Filter by priority (critical, high, medium, low) |
| `min_mrr` | int | Minimum MRR increase threshold |

### Examples

```bash
# Get all recommendations
curl http://localhost:5000/recommendations

# Get high-priority recommendations
curl "http://localhost:5000/recommendations?priority=high"

# Get recommendations for specific client
curl "http://localhost:5000/recommendations?client=Razorpay"

# Get recommendations with MRR > $5000
curl "http://localhost:5000/recommendations?min_mrr=5000"
```

### Response

```json
{
  "success": true,
  "data": {
    "recommendations": [
      {
        "client": "Razorpay",
        "impact": "New KYC rules require stronger verification with liveness detection",
        "recommendation": "Add Liveness Detection",
        "estimated_mrr_increase": "$4,950",
        "priority": "high",
        "reasoning": "Client uses OCR but lacks liveness verification, required by RBI guidelines"
      }
    ],
    "summary": {
      "total": 11,
      "total_mrr_impact": "$61,500",
      "by_priority": {
        "critical": 2,
        "high": 5,
        "medium": 4
      }
    },
    "filters_applied": {
      "client": null,
      "priority": null,
      "min_mrr": null
    }
  },
  "meta": {
    "timestamp": "2026-04-16T22:00:00.000000",
    "response_time_ms": 41.8
  }
}
```

---

## 6. GET /stats

Returns overall system statistics.

### Request

```bash
GET /stats
```

### Examples

```bash
curl http://localhost:5000/stats
```

### Response

```json
{
  "success": true,
  "data": {
    "clients": {
      "total": 7,
      "at_risk": 6,
      "by_industry": {
        "fintech": 4,
        "insurance": 2,
        "investment": 1
      }
    },
    "compliance": {
      "total_rules": 3,
      "compliance_issues": 10
    },
    "recommendations": {
      "total": 11,
      "potential_mrr": "$61,500",
      "by_priority": {
        "critical": 2,
        "high": 5,
        "medium": 4,
        "low": 0
      }
    }
  },
  "meta": {
    "timestamp": "2026-04-16T22:00:00.000000",
    "response_time_ms": 35.2
  }
}
```

---

## 7. GET /health

Health check endpoint.

### Request

```bash
GET /health
```

### Response

```json
{
  "status": "healthy",
  "timestamp": "2026-04-16T22:00:00.000000",
  "services": {
    "client_monitor": "operational",
    "compliance_updater": "operational"
  }
}
```

---

## Response Format

All successful responses follow this structure:

```json
{
  "success": true,
  "data": { ... },
  "meta": {
    "timestamp": "ISO 8601 timestamp",
    "response_time_ms": 45.2
  }
}
```

Error responses:

```json
{
  "success": false,
  "error": "Error message"
}
```

---

## Performance

- **Response Time**: <100ms for most endpoints
- **Caching**: 3-5 minute cache for expensive operations
- **Timeout**: 10 seconds default

### Cache Configuration

| Endpoint | Cache Duration |
|----------|----------------|
| `/clients` | 5 minutes |
| `/compliance-updates` | 3 minutes |
| `/client-impact` | 5 minutes |
| `/recommendations` | 5 minutes |

---

## Error Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 404 | Endpoint or resource not found |
| 500 | Internal server error |

---

## Integration Examples

### Python

```python
import requests

# Get client impact
response = requests.get('http://localhost:5000/client-impact')
data = response.json()

print(f"Total clients: {data['data']['overview']['total_clients']}")
print(f"Potential MRR: {data['data']['overview']['potential_mrr_increase']}")

# Get specific client
response = requests.get('http://localhost:5000/clients/Razorpay')
client = response.json()['data']
print(f"Client: {client['client']['name']}")
print(f"MRR: ${client['client']['mrr']:,}")
```

### JavaScript (fetch)

```javascript
// Get compliance updates
fetch('http://localhost:5000/compliance-updates')
  .then(res => res.json())
  .then(data => {
    console.log('Changes:', data.data.summary.total_changes);
    data.data.changes.forEach(change => {
      console.log(`- ${change.change} (${change.severity})`);
    });
  });

// Get client recommendations
fetch('http://localhost:5000/recommendations?priority=high')
  .then(res => res.json())
  .then(data => {
    console.log('High priority recommendations:', data.data.recommendations.length);
  });
```

### curl

```bash
# Get client impact with pretty JSON
curl -s http://localhost:5000/client-impact | python3 -m json.tool

# Get filtered clients
curl -s "http://localhost:5000/clients?industry=fintech&volume=high"

# Get critical compliance changes
curl -s "http://localhost:5000/compliance-updates?severity=critical"
```

---

## Testing

```bash
# Run Python test suite
python3 test_api.py

# Run curl tests
./test_api_curl.sh

# Manual testing
curl http://localhost:5000/health
```

---

## CORS

CORS is enabled for all origins. Frontend applications can call the API directly:

```javascript
fetch('http://localhost:5000/client-impact')
  .then(res => res.json())
  .then(data => console.log(data));
```

---

## Production Deployment

### Environment Variables

```bash
export FLASK_ENV=production
export FLASK_DEBUG=0
```

### Using gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api_server:app
```

### Docker

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "api_server:app"]
```

---

## Architecture

```
API Server (Flask)
├── /clients              → ClientMonitor
├── /compliance-updates   → ComplianceUpdater
├── /client-impact        → Both systems (integrated)
├── /recommendations      → ClientMonitor
└── /stats                → Both systems
```

**Response Flow:**
1. Request received
2. Check cache
3. Initialize system(s)
4. Load data
5. Process & filter
6. Return JSON
7. Cache result

---

## Rate Limiting

Currently no rate limiting. For production, add:

```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=get_remote_address)

@app.route('/client-impact')
@limiter.limit("10/minute")
def get_client_impact():
    ...
```

---

**Status**: Production-ready API with caching, error handling, and comprehensive endpoints.

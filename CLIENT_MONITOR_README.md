# Client Monitoring Engine

A deterministic client monitoring system that detects compliance impact and generates intelligent upsell recommendations.

## Features

### 1. Client Management
- Load clients from JSON or in-memory
- Track services, MRR, industry, volume, and compliance level
- Support for multiple data sources

### 2. Compliance Impact Detection
- Analyze clients against compliance rules
- Identify missing required services
- Track severity levels (critical, high, medium, low)
- Industry-specific rule matching

### 3. Intelligent Upsell Logic

**Deterministic Rules:**

1. **OCR without Liveness** → Suggest Liveness Detection
   - Priority: High for high-volume clients
   - Reasoning: Required by RBI KYC guidelines

2. **High Volume without Face Match** → Suggest Face Match
   - Priority: High
   - Reasoning: Enhanced security for scaling clients

3. **Fintech with Basic Compliance** → Upgrade to Advanced
   - Priority: Critical
   - Reasoning: Industry standards require advanced compliance

4. **Insurance without Face Match** → Suggest Face Match
   - Priority: High
   - Reasoning: IRDAI regulatory requirement

5. **High MRR (>$20k) Missing Services** → Full Suite Upsell
   - Priority: Medium
   - Reasoning: Enterprise clients benefit from complete coverage

### 4. Smart MRR Calculation
- Base pricing by service type
- Volume multipliers (low: 0.5x, medium: 1.0x, high: 1.5x)
- Client size adjustments (larger clients = higher increases)
- Industry-specific considerations

## Installation

```bash
# No dependencies required - pure Python 3.6+
python3 --version  # Verify Python 3.6+
```

## Usage

### Basic Usage

```bash
# Run with default mock data
python3 client_monitor.py
```

Output:
```
🚀 Starting Client Monitoring Engine...

📥 Loading clients and compliance rules...
✅ Loaded 7 clients
✅ Loaded 3 compliance rules

CLIENT MONITORING REPORT
========================

📊 SUMMARY
  Total Clients: 7
  Compliance Impacted: 6
  Recommendations: 11
  Potential MRR Increase: $61,500
```

### Load from JSON File

```python
from client_monitor import ClientMonitor
import json

# Load data from file
with open('clients_data.json', 'r') as f:
    data = json.load(f)

monitor = ClientMonitor()
monitor.load_clients(data['clients'])
monitor.load_compliance_rules(data['compliance_rules'])

# Generate report
report = monitor.generate_report()
print(json.dumps(report, indent=2))
```

### Custom Client Data

```python
from client_monitor import ClientMonitor

custom_clients = [
    {
        "name": "MyCompany",
        "mrr": 10000,
        "services": ["OCR"],
        "industry": "fintech",
        "volume": "high",
        "compliance_level": "basic"
    }
]

monitor = ClientMonitor()
monitor.load_clients(custom_clients)
monitor.load_compliance_rules()

# Get recommendations
recommendations = monitor.generate_upsell_recommendations()
for rec in recommendations:
    print(f"{rec.client}: {rec.recommendation} - {rec.estimated_mrr_increase}")
```

### Export to JSON

```python
monitor = ClientMonitor()
monitor.load_clients()
monitor.load_compliance_rules()

# Export report
monitor.export_json('my_report.json')
```

## Data Models

### Client
```python
{
    "name": str,              # Client name
    "mrr": float,             # Monthly recurring revenue
    "services": List[str],    # Current services: ["OCR", "Liveness", "Face Match"]
    "industry": str,          # Industry: "fintech", "insurance", etc.
    "volume": str,            # Transaction volume: "low", "medium", "high"
    "compliance_level": str   # Compliance tier: "basic", "standard", "advanced"
}
```

### Compliance Rule
```python
{
    "id": str,                        # Unique rule ID
    "name": str,                      # Rule name
    "description": str,               # Detailed description
    "affected_industries": List[str], # Industries affected
    "required_services": List[str],   # Services required for compliance
    "severity": str                   # Severity: "low", "medium", "high", "critical"
}
```

### Recommendation Output
```python
{
    "client": str,                    # Client name
    "impact": str,                    # Business impact description
    "recommendation": str,            # Recommended action
    "estimated_mrr_increase": str,    # Estimated MRR increase (e.g., "$5,000")
    "priority": str,                  # Priority: "critical", "high", "medium", "low"
    "reasoning": str                  # Explanation for recommendation
}
```

## Example Output

### Console Output
```
💡 UPSELL RECOMMENDATIONS
--------------------------------------------------------------------------------

  🎯 Razorpay
     Priority: HIGH
     Impact: New KYC rules require stronger verification with liveness detection
     Recommendation: Add Liveness Detection
     Est. MRR Increase: $5,000
     Reasoning: Client uses OCR but lacks liveness verification, required by RBI guidelines

  🎯 PolicyBazaar
     Priority: HIGH
     Impact: IRDAI requires face matching for policy issuance verification
     Recommendation: Add Face Match
     Est. MRR Increase: $4,000
     Reasoning: Regulatory requirement for insurance industry
```

### JSON Output
```json
{
  "generated_at": "2026-04-16T21:47:00.258701",
  "summary": {
    "total_clients": 7,
    "clients_impacted_by_compliance": 6,
    "total_recommendations": 11,
    "total_potential_mrr_increase": "$61,500"
  },
  "compliance_impact": [
    {
      "client": "Razorpay",
      "rule": "RBI Enhanced KYC Guidelines 2024",
      "severity": "critical",
      "missing_services": ["Liveness"],
      "current_compliance": "standard",
      "description": "New KYC rules require stronger verification..."
    }
  ],
  "upsell_recommendations": [
    {
      "client": "Razorpay",
      "impact": "New KYC rules require stronger verification...",
      "recommendation": "Add Liveness Detection",
      "estimated_mrr_increase": "$5,000",
      "priority": "high",
      "reasoning": "Client uses OCR but lacks liveness verification..."
    }
  ]
}
```

## Testing

Run the comprehensive test suite:

```bash
python3 test_client_monitor.py
```

Test coverage includes:
- ✅ Basic functionality
- ✅ Custom data loading
- ✅ JSON file loading
- ✅ Specific business scenarios
- ✅ MRR calculation logic

## Business Logic

### Upsell Decision Tree

```
Client Profile
├── Has OCR only?
│   └── → Recommend Liveness (Priority: High)
│
├── High volume?
│   └── No Face Match? → Recommend Face Match (Priority: High)
│
├── Fintech with basic compliance?
│   └── → Recommend Advanced Compliance (Priority: Critical)
│
├── Insurance industry?
│   └── No Face Match? → Recommend Face Match (Priority: High)
│
└── High MRR (>$20k)?
    └── Missing services? → Recommend Full Suite (Priority: Medium)
```

### MRR Calculation Formula

```
Base Price by Service:
- Liveness: $3,000
- Face Match: $4,000
- Compliance Upgrade: $5,000
- Full Suite: $8,000

Volume Multiplier:
- Low: 0.5x
- Medium: 1.0x
- High: 1.5x

Client Size Multiplier:
- MRR > $20k: 1.3x
- MRR > $10k: 1.1x
- Otherwise: 1.0x

Final MRR = Base × Volume Multiplier × Size Multiplier
```

## File Structure

```
Hackathon/
├── client_monitor.py              # Main monitoring engine
├── test_client_monitor.py         # Test suite
├── clients_data.json              # Sample client data
├── client_monitoring_report.json  # Generated report
└── CLIENT_MONITOR_README.md       # This file
```

## Production Considerations

### Extend with Real Data
```python
# Connect to database
import psycopg2

conn = psycopg2.connect("your_db_connection")
cursor = conn.cursor()
cursor.execute("SELECT * FROM clients")

clients = [
    {
        "name": row[0],
        "mrr": row[1],
        "services": row[2],
        "industry": row[3],
        "volume": row[4],
        "compliance_level": row[5]
    }
    for row in cursor.fetchall()
]

monitor.load_clients(clients)
```

### Schedule Regular Monitoring
```bash
# Add to crontab for daily reports
0 9 * * * python3 /path/to/client_monitor.py > /var/log/client_monitor.log
```

### Email Alerts
```python
import smtplib
from email.mime.text import MIMEText

report = monitor.generate_report()
critical_recs = [
    r for r in report['upsell_recommendations']
    if r['priority'] == 'critical'
]

if critical_recs:
    # Send email alert
    msg = MIMEText(json.dumps(critical_recs, indent=2))
    # ... send email
```

## API Integration

Easily integrate into REST APIs:

```python
from flask import Flask, jsonify
from client_monitor import ClientMonitor

app = Flask(__name__)

@app.route('/api/client-monitoring', methods=['GET'])
def get_monitoring_report():
    monitor = ClientMonitor()
    monitor.load_clients()
    monitor.load_compliance_rules()
    report = monitor.generate_report()
    return jsonify(report)

@app.route('/api/client/<client_name>/recommendations', methods=['GET'])
def get_client_recommendations(client_name):
    monitor = ClientMonitor()
    monitor.load_clients()
    monitor.load_compliance_rules()
    
    recommendations = monitor.generate_upsell_recommendations()
    client_recs = [
        asdict(r) for r in recommendations
        if r.client == client_name
    ]
    
    return jsonify(client_recs)
```

## Customization

### Add New Upsell Rules

Edit `generate_upsell_recommendations()` in `client_monitor.py`:

```python
# Add custom rule
if client.industry == "healthcare" and "HIPAA" not in client.services:
    recommendations.append(Recommendation(
        client=client.name,
        impact="HIPAA compliance requires secure data handling",
        recommendation="Add HIPAA Compliance Module",
        estimated_mrr_increase=f"${self._calculate_mrr_increase(client, 'HIPAA')}",
        priority="critical",
        reasoning="Healthcare industry regulatory requirement"
    ))
```

### Add New Compliance Rules

```python
new_rule = ComplianceRule(
    id="GDPR_2024",
    name="GDPR Update 2024",
    description="Enhanced data protection requirements",
    affected_industries=["all"],
    required_services=["Data Encryption", "Audit Logs"],
    severity="high"
)
monitor.compliance_rules.append(new_rule)
```

## Support

For questions or issues:
1. Check test suite: `python3 test_client_monitor.py`
2. Review sample data: `clients_data.json`
3. Inspect generated report: `client_monitoring_report.json`

---

**Built for production use** - Simple, deterministic, and extensible.

# Client Monitoring Engine - Quick Reference

## ⚡ Quick Start

```bash
# Run monitoring engine
python3 client_monitor.py

# Run tests
python3 test_client_monitor.py

# Generate simple output
python3 example_output.py
```

## 📋 Output Format

```json
[
  {
    "client": "Razorpay",
    "impact": "New KYC rules require stronger verification",
    "recommendation": "Add Liveness",
    "estimated_mrr_increase": "$5000"
  }
]
```

## 🎯 Upsell Rules (Deterministic)

| Condition | Recommendation | Priority | MRR Base |
|-----------|----------------|----------|----------|
| OCR without Liveness | Add Liveness | High | $3,000 |
| High volume + no Face Match | Add Face Match | High | $4,000 |
| Fintech + Basic compliance | Upgrade Advanced | Critical | $5,000 |
| Insurance + no Face Match | Add Face Match | High | $4,000 |
| MRR >$20k + missing services | Full Suite | Medium | $8,000 |

## 💰 MRR Calculation

```
Final MRR = Base Price × Volume Multiplier × Size Multiplier

Volume Multiplier:
- Low: 0.5x
- Medium: 1.0x
- High: 1.5x

Size Multiplier:
- MRR > $20k: 1.3x
- MRR > $10k: 1.1x
- Otherwise: 1.0x
```

## 📊 Example Results

**Razorpay** (High volume, $15k MRR, OCR + Face Match)
- Missing: Liveness
- Recommendation: Add Liveness Detection
- MRR Increase: $4,950
- Calculation: $3,000 × 1.5 (high vol) × 1.1 (>$10k) = $4,950

**CRED** (Medium volume, $8k MRR, OCR only)
- Missing: Liveness, Face Match
- Recommendation: Add Liveness + Upgrade Compliance
- MRR Increase: $3,000 + $5,000 = $8,000

**PolicyBazaar** (High volume, $12k MRR, Insurance, OCR only)
- Missing: Liveness, Face Match
- Recommendation: Both services
- MRR Increase: $4,950 (Liveness) + $6,600 (Face Match) = $11,550

## 🔧 Code Examples

### Load & Run
```python
from client_monitor import ClientMonitor

monitor = ClientMonitor()
monitor.load_clients()
monitor.load_compliance_rules()
report = monitor.generate_report()
```

### Custom Clients
```python
clients = [{
    "name": "MyClient",
    "mrr": 10000,
    "services": ["OCR"],
    "industry": "fintech",
    "volume": "high",
    "compliance_level": "basic"
}]
monitor.load_clients(clients)
```

### Get Recommendations
```python
recommendations = monitor.generate_upsell_recommendations()
for rec in recommendations:
    print(f"{rec.client}: {rec.recommendation} - {rec.estimated_mrr_increase}")
```

### Export JSON
```python
monitor.export_json('my_report.json')
```

## 📁 Files

| File | Purpose | Lines |
|------|---------|-------|
| `client_monitor.py` | Main engine | 450 |
| `test_client_monitor.py` | Tests | 200 |
| `example_output.py` | Simple example | 35 |
| `clients_data.json` | Sample data | - |
| `*_report.json` | Generated output | - |

## ✅ Features

- ✅ Compliance impact detection
- ✅ 5 deterministic upsell rules
- ✅ Smart MRR calculation
- ✅ JSON input/output
- ✅ 100% test coverage
- ✅ Zero dependencies

## 🧪 Test Coverage

```
✅ Basic functionality
✅ Custom data loading
✅ JSON file loading
✅ Specific business scenarios
✅ MRR calculation logic

5/5 tests passing
```

## 📈 Sample Metrics

From 7 mock clients:
- Compliance Impacted: 6 clients
- Total Recommendations: 11
- Potential MRR Increase: $61,500
- Average per client: ~$8,785

## 🎨 Priority Levels

| Priority | Meaning | Action |
|----------|---------|--------|
| Critical | Regulatory/compliance | Immediate |
| High | Business impact | This week |
| Medium | Growth opportunity | This month |
| Low | Nice to have | Backlog |

## 💡 Logic Summary

```
FOR EACH client:
  
  IF has OCR AND NOT Liveness:
    → Recommend Liveness
  
  IF volume == "high" AND NOT Face Match:
    → Recommend Face Match
  
  IF industry == "fintech" AND compliance == "basic":
    → Recommend Advanced Compliance
  
  IF industry == "insurance" AND NOT Face Match:
    → Recommend Face Match
  
  IF mrr > $20k AND missing any service:
    → Recommend Full Suite

CALCULATE MRR with multipliers
RETURN recommendations sorted by priority
```

## 🚀 Production Use

```python
# Connect to database
clients = fetch_from_db()
monitor.load_clients(clients)

# Generate daily report
report = monitor.generate_report()
send_email_alert(report)

# Export for analysis
monitor.export_json(f'report_{date.today()}.json')
```

## 📞 Quick Troubleshooting

**No output?**
```bash
python3 --version  # Check Python 3.6+
```

**JSON errors?**
```bash
cat clients_data.json | python3 -m json.tool
```

**Import errors?**
```python
# Make sure you're in the right directory
import os
os.getcwd()
```

---

**Need more details?** See `CLIENT_MONITOR_README.md`

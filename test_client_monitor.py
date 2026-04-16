#!/usr/bin/env python3
"""
Test script for Client Monitoring Engine
"""

import json
from client_monitor import ClientMonitor


def test_basic_functionality():
    """Test basic monitor functionality"""
    print("🧪 Testing Client Monitor...\n")

    monitor = ClientMonitor()
    monitor.load_clients()
    monitor.load_compliance_rules()

    # Test compliance detection
    print("1️⃣ Testing Compliance Impact Detection...")
    impact = monitor.detect_compliance_impact()
    assert len(impact) > 0, "Should detect compliance impact"
    print(f"   ✅ Detected {len(impact)} compliance impacts\n")

    # Test upsell recommendations
    print("2️⃣ Testing Upsell Recommendations...")
    recommendations = monitor.generate_upsell_recommendations()
    assert len(recommendations) > 0, "Should generate recommendations"
    print(f"   ✅ Generated {len(recommendations)} recommendations\n")

    # Test report generation
    print("3️⃣ Testing Report Generation...")
    report = monitor.generate_report()
    assert "summary" in report, "Report should have summary"
    assert "compliance_impact" in report, "Report should have compliance impact"
    assert "upsell_recommendations" in report, "Report should have recommendations"
    print("   ✅ Report generated successfully\n")

    return True


def test_custom_data():
    """Test with custom client data"""
    print("🧪 Testing with Custom Data...\n")

    custom_clients = [
        {
            "name": "TestClient",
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

    recommendations = monitor.generate_upsell_recommendations()

    # Should recommend Liveness for OCR-only fintech client
    liveness_rec = [r for r in recommendations if "Liveness" in r.recommendation]
    assert len(liveness_rec) > 0, "Should recommend Liveness"
    print("   ✅ Custom data test passed\n")

    return True


def test_json_loading():
    """Test loading from JSON file"""
    print("🧪 Testing JSON File Loading...\n")

    try:
        with open('clients_data.json', 'r') as f:
            data = json.load(f)

        monitor = ClientMonitor()
        monitor.load_clients(data['clients'])
        monitor.load_compliance_rules(data['compliance_rules'])

        report = monitor.generate_report()
        print(f"   ✅ Loaded {len(data['clients'])} clients from JSON")
        print(f"   ✅ Loaded {len(data['compliance_rules'])} rules from JSON\n")

        return True
    except FileNotFoundError:
        print("   ⚠️  clients_data.json not found, skipping\n")
        return True


def test_specific_scenarios():
    """Test specific business logic scenarios"""
    print("🧪 Testing Specific Scenarios...\n")

    # Scenario 1: OCR without Liveness
    print("   Scenario 1: OCR without Liveness")
    monitor = ClientMonitor()
    monitor.load_clients([{
        "name": "OCROnly",
        "mrr": 5000,
        "services": ["OCR"],
        "industry": "fintech",
        "volume": "medium",
        "compliance_level": "basic"
    }])
    monitor.load_compliance_rules()
    recs = monitor.generate_upsell_recommendations()
    liveness_recs = [r for r in recs if "Liveness" in r.recommendation]
    assert len(liveness_recs) > 0, "Should recommend Liveness"
    print("   ✅ Liveness recommendation generated\n")

    # Scenario 2: High volume without Face Match
    print("   Scenario 2: High volume without Face Match")
    monitor = ClientMonitor()
    monitor.load_clients([{
        "name": "HighVolume",
        "mrr": 20000,
        "services": ["OCR", "Liveness"],
        "industry": "fintech",
        "volume": "high",
        "compliance_level": "advanced"
    }])
    monitor.load_compliance_rules()
    recs = monitor.generate_upsell_recommendations()
    face_recs = [r for r in recs if "Face Match" in r.recommendation]
    assert len(face_recs) > 0, "Should recommend Face Match"
    print("   ✅ Face Match recommendation generated\n")

    # Scenario 3: Insurance without Face Match
    print("   Scenario 3: Insurance without Face Match")
    monitor = ClientMonitor()
    monitor.load_clients([{
        "name": "InsuranceCo",
        "mrr": 8000,
        "services": ["OCR"],
        "industry": "insurance",
        "volume": "medium",
        "compliance_level": "standard"
    }])
    monitor.load_compliance_rules()
    recs = monitor.generate_upsell_recommendations()
    insurance_recs = [r for r in recs if r.client == "InsuranceCo"]
    assert len(insurance_recs) > 0, "Should generate insurance recommendations"
    print("   ✅ Insurance-specific recommendations generated\n")

    return True


def test_mrr_calculation():
    """Test MRR increase calculations"""
    print("🧪 Testing MRR Calculations...\n")

    # High volume should have higher MRR increase than low volume
    monitor = ClientMonitor()

    high_vol_clients = [{
        "name": "HighVol",
        "mrr": 15000,
        "services": ["OCR"],
        "industry": "fintech",
        "volume": "high",
        "compliance_level": "standard"
    }]

    low_vol_clients = [{
        "name": "LowVol",
        "mrr": 5000,
        "services": ["OCR"],
        "industry": "fintech",
        "volume": "low",
        "compliance_level": "standard"
    }]

    # Test high volume
    monitor.load_clients(high_vol_clients)
    monitor.load_compliance_rules()
    high_recs = monitor.generate_upsell_recommendations()

    # Test low volume
    monitor.load_clients(low_vol_clients)
    monitor.load_compliance_rules()
    low_recs = monitor.generate_upsell_recommendations()

    # Extract MRR values
    high_mrr = int(high_recs[0].estimated_mrr_increase.replace('$', '').replace(',', ''))
    low_mrr = int(low_recs[0].estimated_mrr_increase.replace('$', '').replace(',', ''))

    assert high_mrr > low_mrr, "High volume should have higher MRR increase"
    print(f"   ✅ High volume MRR: ${high_mrr:,}")
    print(f"   ✅ Low volume MRR: ${low_mrr:,}")
    print(f"   ✅ Calculation logic verified\n")

    return True


def run_all_tests():
    """Run all tests"""
    print("="*80)
    print("CLIENT MONITORING ENGINE - TEST SUITE")
    print("="*80 + "\n")

    tests = [
        ("Basic Functionality", test_basic_functionality),
        ("Custom Data", test_custom_data),
        ("JSON Loading", test_json_loading),
        ("Specific Scenarios", test_specific_scenarios),
        ("MRR Calculations", test_mrr_calculation),
    ]

    passed = 0
    failed = 0

    for name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except AssertionError as e:
            print(f"   ❌ {name} failed: {e}\n")
            failed += 1
        except Exception as e:
            print(f"   ❌ {name} error: {e}\n")
            failed += 1

    print("="*80)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("="*80 + "\n")

    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)

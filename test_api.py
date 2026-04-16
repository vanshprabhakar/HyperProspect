#!/usr/bin/env python3
"""
Test script for API endpoints
Tests all endpoints and validates responses
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000"


def test_endpoint(name, url, expected_keys=None):
    """Test a single endpoint"""
    print(f"\n📡 Testing: {name}")
    print(f"   URL: {url}")

    try:
        start = time.time()
        response = requests.get(url, timeout=10)
        duration = round((time.time() - start) * 1000, 2)

        print(f"   Status: {response.status_code}")
        print(f"   Response Time: {duration}ms")

        if response.status_code == 200:
            data = response.json()

            # Check for expected keys
            if expected_keys:
                missing = [k for k in expected_keys if k not in data]
                if missing:
                    print(f"   ⚠️  Missing keys: {missing}")
                else:
                    print(f"   ✅ All expected keys present")

            # Show sample data
            print(f"   Sample: {json.dumps(data, indent=2)[:200]}...")

            return True
        else:
            print(f"   ❌ Error: {response.text}")
            return False

    except Exception as e:
        print(f"   ❌ Exception: {e}")
        return False


def run_tests():
    """Run all API tests"""
    print("="*80)
    print("API ENDPOINT TESTS")
    print("="*80)

    # Check if server is running
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=2)
        if response.status_code != 200:
            print("\n❌ Server not responding. Please start the server first:")
            print("   python3 api_server.py")
            return False
    except:
        print("\n❌ Cannot connect to server. Please start it first:")
        print("   python3 api_server.py")
        return False

    print("\n✅ Server is running\n")

    tests = [
        ("Root / Health Check", f"{BASE_URL}/", ["name", "version", "status"]),
        ("Health Endpoint", f"{BASE_URL}/health", ["status", "services"]),
        ("GET /clients", f"{BASE_URL}/clients", ["success", "data"]),
        ("GET /clients (filtered)", f"{BASE_URL}/clients?industry=fintech", ["success", "data"]),
        ("GET /clients/<name>", f"{BASE_URL}/clients/Razorpay", ["success", "data"]),
        ("GET /compliance-updates", f"{BASE_URL}/compliance-updates", ["success", "data"]),
        ("GET /client-impact", f"{BASE_URL}/client-impact", ["success", "data"]),
        ("GET /recommendations", f"{BASE_URL}/recommendations", ["success", "data"]),
        ("GET /recommendations (filtered)", f"{BASE_URL}/recommendations?priority=high", ["success", "data"]),
        ("GET /stats", f"{BASE_URL}/stats", ["success", "data"]),
    ]

    passed = 0
    failed = 0

    for name, url, expected_keys in tests:
        if test_endpoint(name, url, expected_keys):
            passed += 1
        else:
            failed += 1
        time.sleep(0.5)  # Small delay between requests

    print("\n" + "="*80)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("="*80 + "\n")

    # Detailed example outputs
    if passed > 0:
        print("\n" + "="*80)
        print("SAMPLE API RESPONSES")
        print("="*80)

        print("\n1️⃣  GET /clients")
        print("-"*80)
        try:
            resp = requests.get(f"{BASE_URL}/clients").json()
            print(json.dumps(resp, indent=2)[:500] + "...")
        except:
            pass

        print("\n2️⃣  GET /compliance-updates")
        print("-"*80)
        try:
            resp = requests.get(f"{BASE_URL}/compliance-updates").json()
            print(json.dumps(resp, indent=2)[:500] + "...")
        except:
            pass

        print("\n3️⃣  GET /client-impact")
        print("-"*80)
        try:
            resp = requests.get(f"{BASE_URL}/client-impact").json()
            print(json.dumps(resp, indent=2)[:500] + "...")
        except:
            pass

    return failed == 0


if __name__ == "__main__":
    print("🧪 API Test Suite")
    print("Make sure the API server is running first!\n")
    print("Start server: python3 api_server.py\n")

    input("Press Enter to start tests...")

    success = run_tests()
    exit(0 if success else 1)

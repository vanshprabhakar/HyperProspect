#!/bin/bash

# Quick API Test Script using curl
# Tests all endpoints

BASE_URL="http://localhost:5000"

echo "=========================================="
echo "API ENDPOINT TESTS (curl)"
echo "=========================================="
echo

# Test 1: Root
echo "1️⃣  GET /"
echo "----------------------------------------"
curl -s $BASE_URL/ | python3 -m json.tool | head -20
echo
echo

# Test 2: Health
echo "2️⃣  GET /health"
echo "----------------------------------------"
curl -s $BASE_URL/health | python3 -m json.tool
echo
echo

# Test 3: Clients
echo "3️⃣  GET /clients"
echo "----------------------------------------"
curl -s $BASE_URL/clients | python3 -m json.tool | head -50
echo
echo

# Test 4: Compliance Updates
echo "4️⃣  GET /compliance-updates"
echo "----------------------------------------"
curl -s $BASE_URL/compliance-updates | python3 -m json.tool | head -50
echo
echo

# Test 5: Client Impact (Main endpoint)
echo "5️⃣  GET /client-impact"
echo "----------------------------------------"
curl -s $BASE_URL/client-impact | python3 -m json.tool | head -60
echo
echo

# Test 6: Recommendations
echo "6️⃣  GET /recommendations"
echo "----------------------------------------"
curl -s $BASE_URL/recommendations | python3 -m json.tool | head -40
echo
echo

# Test 7: Stats
echo "7️⃣  GET /stats"
echo "----------------------------------------"
curl -s $BASE_URL/stats | python3 -m json.tool
echo
echo

# Test 8: Filtered query
echo "8️⃣  GET /clients?industry=fintech"
echo "----------------------------------------"
curl -s "$BASE_URL/clients?industry=fintech" | python3 -m json.tool | head -30
echo
echo

echo "=========================================="
echo "✅ Tests Complete"
echo "=========================================="

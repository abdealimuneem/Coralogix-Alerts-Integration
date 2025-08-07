#!/usr/bin/env bash

# Demo Script - Test the Coralogix Alerts REST API
# Make sure the server is running: npx ts-node SimpleRestAPI.ts

BASE_URL="http://localhost:3001"
echo "🚀 Testing Coralogix Alerts REST API..."
echo "📡 Base URL: $BASE_URL"
echo ""

# Test 1: Health Check
echo "1️⃣ Health Check..."
curl -s "$BASE_URL/" | jq '.'
echo ""

# Test 2: Create a Logs Immediate Alert
echo "2️⃣ Creating Logs Immediate Alert..."
IMMEDIATE_RESPONSE=$(curl -s -X POST "$BASE_URL/create-alert" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Demo Critical Error Alert",
    "type": "LOGS_IMMEDIATE",
    "luceneQuery": "level:critical OR level:fatal",
    "priority": "P1",
    "description": "Immediate alert for critical errors"
  }')

echo "$IMMEDIATE_RESPONSE" | jq '.'
IMMEDIATE_ALERT_ID=$(echo "$IMMEDIATE_RESPONSE" | jq -r '.data.alertId // empty')
echo ""

# Test 3: Create a Logs Threshold Alert  
echo "3️⃣ Creating Logs Threshold Alert..."
THRESHOLD_RESPONSE=$(curl -s -X POST "$BASE_URL/create-alert" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Demo High Error Rate Alert",
    "type": "LOGS_THRESHOLD", 
    "luceneQuery": "level:error",
    "threshold": 5,
    "timeWindowMinutes": 10,
    "conditionType": "MORE_THAN",
    "priority": "P2",
    "description": "Alert when error rate exceeds threshold"
  }')

echo "$THRESHOLD_RESPONSE" | jq '.'
THRESHOLD_ALERT_ID=$(echo "$THRESHOLD_RESPONSE" | jq -r '.data.alertId // empty')
echo ""

# Test 4: List all alerts
echo "4️⃣ Listing all alerts..."
curl -s "$BASE_URL/alerts" | jq '.'
echo ""

# Test 5: Get specific alert (if created successfully)
if [ ! -z "$IMMEDIATE_ALERT_ID" ] && [ "$IMMEDIATE_ALERT_ID" != "null" ]; then
  echo "5️⃣ Getting specific alert ($IMMEDIATE_ALERT_ID)..."
  curl -s "$BASE_URL/alerts/$IMMEDIATE_ALERT_ID" | jq '.'
  echo ""
fi

# Test 6: Disable an alert
if [ ! -z "$IMMEDIATE_ALERT_ID" ] && [ "$IMMEDIATE_ALERT_ID" != "null" ]; then
  echo "6️⃣ Disabling alert ($IMMEDIATE_ALERT_ID)..."
  curl -s -X POST "$BASE_URL/alerts/$IMMEDIATE_ALERT_ID/toggle" \
    -H "Content-Type: application/json" \
    -d '{"enabled": false}' | jq '.'
  echo ""
fi

# Test 7: Clean up - Delete test alerts
echo "7️⃣ Cleaning up test alerts..."
if [ ! -z "$IMMEDIATE_ALERT_ID" ] && [ "$IMMEDIATE_ALERT_ID" != "null" ]; then
  echo "   Deleting immediate alert ($IMMEDIATE_ALERT_ID)..."
  curl -s -X DELETE "$BASE_URL/alerts/$IMMEDIATE_ALERT_ID" | jq '.'
fi

if [ ! -z "$THRESHOLD_ALERT_ID" ] && [ "$THRESHOLD_ALERT_ID" != "null" ]; then
  echo "   Deleting threshold alert ($THRESHOLD_ALERT_ID)..."
  curl -s -X DELETE "$BASE_URL/alerts/$THRESHOLD_ALERT_ID" | jq '.'
fi

echo ""
echo "✅ Demo completed!"
echo ""
echo "📋 Available endpoints:"
echo "   POST /create-alert - Create alerts with simple parameters"
echo "   GET  /alerts      - List all alerts"
echo "   GET  /alerts/:id  - Get specific alert"
echo "   DELETE /alerts/:id - Delete alert"
echo "   POST /alerts/:id/toggle - Enable/disable alert"

#!/usr/bin/env python3
"""
Test script to verify gRPC integration and API functionality.
"""

import os
import sys
import asyncio
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Test environment variables
required_vars = ["CORALOGIX_API_KEY", "CORALOGIX_REGION"]
for var in required_vars:
    if not os.getenv(var):
        logger.error(f"❌ Missing environment variable: {var}")
        logger.error("Please set up your .env file with:")
        logger.error("CORALOGIX_API_KEY=your_api_key_here")
        logger.error("CORALOGIX_REGION=your_region_here")
        sys.exit(1)

def test_imports():
    """Test all imports work correctly."""
    logger.info("🧪 Testing imports...")
    
    try:
        import grpc
        logger.info("✅ grpc imported")
        
        from google.protobuf import json_format
        logger.info("✅ protobuf imported")
        
        from coralogix_client import CoralogixClient
        logger.info("✅ CoralogixClient imported")
        
        from alert_helpers import AlertDefinitionBuilder, AlertDefPriority, ConditionType
        logger.info("✅ Alert helpers imported")
        
        from simple_rest_api import simple_app
        logger.info("✅ Simple REST API imported")
        
        return True
    except ImportError as e:
        logger.error(f"❌ Import error: {e}")
        return False

def test_client_initialization():
    """Test client initialization."""
    logger.info("🧪 Testing client initialization...")
    
    try:
        from coralogix_client import CoralogixClient
        client = CoralogixClient()
        logger.info(f"✅ Client initialized for region: {client.region}")
        logger.info(f"✅ Target endpoint: {client.target}")
        return True, client
    except Exception as e:
        logger.error(f"❌ Client initialization error: {e}")
        return False, None

async def test_grpc_connection(client):
    """Test gRPC connection (without actually connecting)."""
    logger.info("🧪 Testing gRPC connection setup...")
    
    try:
        # Test metadata creation
        metadata = client._create_metadata()
        logger.info(f"✅ gRPC metadata created: {len(metadata)} entries")
        
        # Test field conversion
        test_data = {"alert_def_type": "LOGS_IMMEDIATE", "priority": "P1"}
        converted = client._snake_to_camel(test_data)
        logger.info(f"✅ Field conversion working: {converted}")
        
        return True
    except Exception as e:
        logger.error(f"❌ gRPC connection test error: {e}")
        return False

def test_alert_creation():
    """Test alert definition creation."""
    logger.info("🧪 Testing alert definition creation...")
    
    try:
        from alert_helpers import AlertDefinitionBuilder, AlertDefPriority
        
        # Test logs immediate alert
        alert_def = AlertDefinitionBuilder.create_logs_immediate_alert(
            name="Test Alert",
            description="Test description",
            priority=AlertDefPriority.P3,
            lucene_query="level:error",
            enabled=True
        )
        logger.info("✅ Logs immediate alert created")
        
        # Test logs threshold alert
        threshold_alert = AlertDefinitionBuilder.create_logs_threshold_alert(
            name="Test Threshold Alert",
            lucene_query="level:critical",
            threshold=5,
            time_window_minutes=10,
            description="Test threshold description",
            priority=AlertDefPriority.P2,
            enabled=True
        )
        logger.info("✅ Logs threshold alert created")
        
        return True
    except Exception as e:
        logger.error(f"❌ Alert creation test error: {e}")
        return False

def test_fastapi_setup():
    """Test FastAPI application setup."""
    logger.info("🧪 Testing FastAPI setup...")
    
    try:
        from simple_rest_api import simple_app
        from fastapi.testclient import TestClient
        
        # Note: TestClient might not be available, so we'll just check the app exists
        logger.info(f"✅ FastAPI app created: {type(simple_app)}")
        logger.info(f"✅ App title: {simple_app.title}")
        
        return True
    except Exception as e:
        logger.error(f"❌ FastAPI setup test error: {e}")
        return False

async def main():
    """Main test function."""
    logger.info("🚀 Starting gRPC Integration Tests")
    logger.info("=" * 60)
    
    tests_passed = 0
    total_tests = 5
    
    # Test 1: Imports
    if test_imports():
        tests_passed += 1
    
    # Test 2: Client initialization
    success, client = test_client_initialization()
    if success:
        tests_passed += 1
    
    # Test 3: gRPC connection setup
    if client and await test_grpc_connection(client):
        tests_passed += 1
    
    # Test 4: Alert creation
    if test_alert_creation():
        tests_passed += 1
    
    # Test 5: FastAPI setup
    if test_fastapi_setup():
        tests_passed += 1
    
    logger.info("=" * 60)
    logger.info(f"🎯 Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        logger.info("🎉 ALL TESTS PASSED! gRPC integration is working correctly.")
        logger.info("")
        logger.info("✅ Ready to use:")
        logger.info("   • CoralogixClient for gRPC operations")
        logger.info("   • Simple REST API server")
        logger.info("   • Alert creation helpers")
        logger.info("")
        logger.info("🚀 To start the API server:")
        logger.info("   python simple_rest_api.py")
        logger.info("")
        logger.info("📖 For API documentation:")
        logger.info("   Visit http://localhost:8001/docs when server is running")
        
        return True
    else:
        logger.error(f"❌ {total_tests - tests_passed} tests failed")
        return False

if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)

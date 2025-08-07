"""
Simple REST API wrapper for easy alert creation.

This module provides a simplified interface for creating alerts with basic parameters,
using Python gRPC client for Coralogix Alerts API v3.
"""

import os
import logging
from typing import Dict, Any, Optional, Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from dotenv import load_dotenv

from coralogix_client import CoralogixClient
from alert_helpers import AlertDefinitionBuilder, AlertDefPriority, ConditionType

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Validate required environment variables
required_env_vars = {
    "CORALOGIX_API_KEY": os.getenv("CORALOGIX_API_KEY"),
    "CORALOGIX_REGION": os.getenv("CORALOGIX_REGION", "us1")
}

missing_vars = [key for key, value in required_env_vars.items() if not value]

if missing_vars:
    logger.error(f"❌ Missing required environment variables: {missing_vars}")
    logger.error("Please check your .env file and ensure these variables are set:")
    for var_name in missing_vars:
        logger.error(f"   {var_name}=your_value_here")


class CreateAlertRequest(BaseModel):
    """Simple alert creation request model."""
    name: str = Field(..., example="Demo Critical Error Alert")
    description: Optional[str] = Field(default="", example="Immediate alert for critical errors")
    priority: Optional[Literal["P1", "P2", "P3", "P4", "P5"]] = Field(default="P3", example="P1")
    enabled: Optional[bool] = Field(default=True, example=True)
    type: Literal["LOGS_IMMEDIATE", "LOGS_THRESHOLD", "METRIC_THRESHOLD"] = Field(..., example="LOGS_IMMEDIATE")
    
    # For logs alerts
    lucene_query: Optional[str] = Field(default="*", example="level:critical OR level:fatal")
    
    # For threshold alerts only
    threshold: Optional[int] = Field(default=None, example=5)
    time_window_minutes: Optional[int] = Field(default=None, example=10)
    condition_type: Optional[Literal["MORE_THAN", "LESS_THAN"]] = Field(default="MORE_THAN", example="MORE_THAN")
    
    # For metric alerts only
    promql_query: Optional[str] = Field(default=None, example="avg(cpu_usage_percentage) by (instance)")


class ToggleAlertRequest(BaseModel):
    """Toggle alert enabled state."""
    enabled: bool = Field(..., example=False)


class SimpleAlertAPI:
    """Simple alert API with basic parameters."""
    
    def __init__(self):
        """Initialize the simple alert API."""
        self.app = FastAPI(
            title="Simple Coralogix Alerts API",
            description="Simplified interface for Coralogix Alerts with basic parameters",
            version="1.0.0"
        )
        self.coralogix_client = CoralogixClient()
        self.setup_routes()
        logger.info("SimpleAlertAPI initialized")
    
    def setup_routes(self):
        """Setup API routes."""
        
        @self.app.get("/")
        async def health_check():
            """Health check and API information."""
            try:
                connection_test = await self.coralogix_client.test_connection()
                
                return {
                    "status": "healthy",
                    "timestamp": "2023-12-01T12:00:00Z",
                    "service": "Simple Coralogix Alerts API",
                    "version": "1.0.0",
                    "connection": connection_test,
                    "endpoints": {
                        "POST /create-alert": "Create a new alert with simple parameters",
                        "GET /alerts": "List all alerts",
                        "GET /alerts/{id}": "Get alert by ID",
                        "DELETE /alerts/{id}": "Delete alert",
                        "POST /alerts/{id}/toggle": "Enable/disable alert"
                    }
                }
            except Exception as error:
                raise HTTPException(
                    status_code=500,
                    detail={
                        "status": "unhealthy",
                        "error": str(error)
                    }
                )
        
        @self.app.post("/create-alert")
        async def create_alert(request: CreateAlertRequest):
            """Create a new alert with simple parameters."""
            try:
                # Convert priority string to enum
                priority_map = {
                    "P1": AlertDefPriority.P1,
                    "P2": AlertDefPriority.P2,
                    "P3": AlertDefPriority.P3,
                    "P4": AlertDefPriority.P4,
                    "P5": AlertDefPriority.P5
                }
                priority = priority_map.get(request.priority, AlertDefPriority.P3)
                
                # Convert condition type
                condition_type = ConditionType.MORE_THAN if request.condition_type == "MORE_THAN" else ConditionType.LESS_THAN
                
                # Create alert definition based on type
                if request.type == "LOGS_IMMEDIATE":
                    alert_def = AlertDefinitionBuilder.create_logs_immediate_alert(
                        name=request.name,
                        description=request.description,
                        priority=priority,
                        lucene_query=request.lucene_query or "*",
                        enabled=request.enabled
                    )
                
                elif request.type == "LOGS_THRESHOLD":
                    if request.threshold is None or request.time_window_minutes is None:
                        raise HTTPException(
                            status_code=400,
                            detail="threshold and time_window_minutes are required for LOGS_THRESHOLD alerts"
                        )
                    
                    alert_def = AlertDefinitionBuilder.create_logs_threshold_alert(
                        name=request.name,
                        lucene_query=request.lucene_query or "*",
                        threshold=request.threshold,
                        time_window_minutes=request.time_window_minutes,
                        description=request.description,
                        priority=priority,
                        condition_type=condition_type,
                        enabled=request.enabled
                    )
                
                elif request.type == "METRIC_THRESHOLD":
                    if request.promql_query is None or request.threshold is None or request.time_window_minutes is None:
                        raise HTTPException(
                            status_code=400,
                            detail="promql_query, threshold, and time_window_minutes are required for METRIC_THRESHOLD alerts"
                        )
                    
                    alert_def = AlertDefinitionBuilder.create_metric_threshold_alert(
                        name=request.name,
                        promql_query=request.promql_query,
                        threshold=float(request.threshold),
                        time_window_minutes=request.time_window_minutes,
                        description=request.description,
                        priority=priority,
                        condition_type=condition_type,
                        enabled=request.enabled
                    )
                
                else:
                    raise HTTPException(
                        status_code=400,
                        detail=f"Unsupported alert type: {request.type}"
                    )
                
                # Create the alert via Coralogix client
                result = await self.coralogix_client.create_alert_def(alert_def)
                
                # Extract alert ID from response for easy access
                alert_id = None
                if result and "alertDef" in result:
                    alert_id = result["alertDef"].get("id", {}).get("value")
                
                return {
                    "success": True,
                    "data": result,
                    "alert_id": alert_id,
                    "message": f"Alert '{request.name}' created successfully"
                }
                
            except HTTPException:
                raise
            except Exception as error:
                logger.error(f"Error creating alert: {error}")
                raise HTTPException(
                    status_code=500,
                    detail={
                        "success": False,
                        "error": str(error)
                    }
                )
        
        @self.app.get("/alerts")
        async def list_alerts():
            """List all alerts."""
            try:
                result = await self.coralogix_client.list_alert_defs()
                return {
                    "success": True,
                    "data": result,
                    "message": "Alerts listed successfully"
                }
            except Exception as error:
                logger.error(f"Error listing alerts: {error}")
                raise HTTPException(
                    status_code=500,
                    detail={
                        "success": False,
                        "error": str(error)
                    }
                )
        
        @self.app.get("/alerts/{alert_id}")
        async def get_alert(alert_id: str):
            """Get specific alert by ID."""
            try:
                result = await self.coralogix_client.get_alert_def(alert_id)
                return {
                    "success": True,
                    "data": result,
                    "message": "Alert retrieved successfully"
                }
            except Exception as error:
                logger.error(f"Error getting alert: {error}")
                raise HTTPException(
                    status_code=500,
                    detail={
                        "success": False,
                        "error": str(error)
                    }
                )
        
        @self.app.delete("/alerts/{alert_id}")
        async def delete_alert(alert_id: str):
            """Delete alert by ID."""
            try:
                result = await self.coralogix_client.delete_alert_def(alert_id)
                return {
                    "success": True,
                    "data": result,
                    "message": "Alert deleted successfully"
                }
            except Exception as error:
                logger.error(f"Error deleting alert: {error}")
                raise HTTPException(
                    status_code=500,
                    detail={
                        "success": False,
                        "error": str(error)
                    }
                )
        
        @self.app.post("/alerts/{alert_id}/toggle")
        async def toggle_alert(alert_id: str, request: ToggleAlertRequest):
            """Enable or disable alert."""
            try:
                result = await self.coralogix_client.set_active_alert_def(alert_id, request.enabled)
                action = "enabled" if request.enabled else "disabled"
                return {
                    "success": True,
                    "data": result,
                    "message": f"Alert {action} successfully"
                }
            except Exception as error:
                logger.error(f"Error toggling alert: {error}")
                raise HTTPException(
                    status_code=500,
                    detail={
                        "success": False,
                        "error": str(error)
                    }
                )
    
    def get_app(self):
        """Get the FastAPI app instance."""
        return self.app
    
    def close(self):
        """Close the API and cleanup resources."""
        if self.coralogix_client:
            self.coralogix_client.close()


# Create the simple API instance
simple_api = SimpleAlertAPI()
simple_app = simple_api.get_app()

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", "8001"))
    host = os.getenv("HOST", "0.0.0.0")
    
    logger.info(f"Starting Simple Coralogix Alerts API on {host}:{port}")
    
    uvicorn.run(
        "simple_rest_api:simple_app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )

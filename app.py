"""
Main FastAPI application for Coralogix Alerts API.

This module sets up the FastAPI application with all routes and middleware
for the Coralogix Alerts API service.
"""

import os
import logging
from typing import Dict, Any, Optional
from fastapi import FastAPI, HTTPException, Request, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from dotenv import load_dotenv

from alert_controller import alert_controller
from alert_helpers import get_alert_field_definitions

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# FastAPI app initialization
app = FastAPI(
    title="Coralogix Alerts API",
    description="Python gRPC client for Coralogix Alerts API v3",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response validation
class AlertDefProperties(BaseModel):
    """Alert definition properties model."""
    name: Dict[str, str] = Field(..., example={"value": "My Alert"})
    description: Optional[Dict[str, str]] = Field(default={"value": ""}, example={"value": "Alert description"})
    enabled: Optional[Dict[str, bool]] = Field(default={"value": True}, example={"value": True})
    priority: str = Field(..., example="ALERT_DEF_PRIORITY_P3")
    type: Optional[str] = Field(default=None, example="ALERT_DEF_TYPE_LOGS_THRESHOLD")
    # Add other fields as needed


class CreateAlertRequest(BaseModel):
    """Request model for creating alerts."""
    alert_def_properties: AlertDefProperties


class ToggleAlertRequest(BaseModel):
    """Request model for toggling alert state."""
    enabled: bool = Field(..., example=True)


class StandardResponse(BaseModel):
    """Standard API response model."""
    success: bool
    data: Optional[Dict[str, Any]] = None
    message: str


# Root endpoint
@app.get("/", response_model=Dict[str, Any])
async def root():
    """
    Root endpoint with API information.
    
    Returns:
        API information and available endpoints
    """
    return {
        "message": "Coralogix Alerts API is running",
        "timestamp": "2023-12-01T12:00:00Z",  # In real app, use datetime.utcnow()
        "version": "1.0.0",
        "language": "Python",
        "framework": "FastAPI",
        "endpoints": {
            "POST /alerts": "Create a new alert",
            "GET /alerts": "List all alerts",
            "GET /alerts/{id}": "Get alert by ID",
            "GET /alerts/version/{version_id}": "Get alert by version ID",
            "PUT /alerts/{id}": "Update alert",
            "DELETE /alerts/{id}": "Delete alert",
            "POST /alerts/{id}/activate": "Enable/disable alert",
            "GET /alerts/download": "Download all alerts",
            "GET /field-definitions": "Get alert field definitions"
        }
    }


# Health check endpoint
@app.get("/health", response_model=Dict[str, Any])
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        Health status information
    """
    return await alert_controller.health_check()


# Get field definitions
@app.get("/field-definitions", response_model=Dict[str, Any])
async def get_field_definitions():
    """
    Get comprehensive field definitions for creating alerts.
    
    Returns:
        Field definitions and examples
    """
    return {
        "success": True,
        "data": get_alert_field_definitions(),
        "message": "Field definitions retrieved successfully"
    }


# Alert routes
@app.post("/alerts", response_model=StandardResponse)
async def create_alert(request: CreateAlertRequest):
    """
    Create a new alert definition.
    
    Args:
        request: Alert creation request
        
    Returns:
        Created alert response
    """
    alert_def_body = {"alert_def_properties": request.alert_def_properties.dict()}
    return await alert_controller.create_alert(alert_def_body)


@app.get("/alerts", response_model=StandardResponse)
async def list_alerts(
    page_size: Optional[int] = Query(None, description="Number of alerts per page"),
    page_token: Optional[str] = Query(None, description="Pagination token")
):
    """
    List alert definitions with optional pagination.
    
    Args:
        page_size: Number of alerts per page
        page_token: Pagination token
        
    Returns:
        List of alert definitions
    """
    return await alert_controller.list_alerts(page_size=page_size, page_token=page_token)


@app.get("/alerts/download", response_model=StandardResponse)
async def download_alerts():
    """
    Download all accessible alerts.
    
    Returns:
        Downloaded alerts data
    """
    return await alert_controller.download_alerts()


@app.get("/alerts/version/{version_id}", response_model=StandardResponse)
async def get_alert_by_version(version_id: str):
    """
    Retrieve an alert definition by version ID.
    
    Args:
        version_id: The alert version ID
        
    Returns:
        Alert definition
    """
    return await alert_controller.get_alert_by_version(version_id)


@app.get("/alerts/{alert_id}", response_model=StandardResponse)
async def get_alert(alert_id: str):
    """
    Retrieve an alert definition by ID.
    
    Args:
        alert_id: The alert definition ID
        
    Returns:
        Alert definition
    """
    return await alert_controller.get_alert(alert_id)


@app.put("/alerts/{alert_id}", response_model=StandardResponse)
async def update_alert(alert_id: str, alert_def_properties: Dict[str, Any]):
    """
    Update an existing alert definition.
    
    Args:
        alert_id: The alert definition ID
        alert_def_properties: Updated alert properties
        
    Returns:
        Updated alert response
    """
    return await alert_controller.update_alert(alert_id, alert_def_properties)


@app.delete("/alerts/{alert_id}", response_model=StandardResponse)
async def delete_alert(alert_id: str):
    """
    Delete an alert definition.
    
    Args:
        alert_id: The alert definition ID
        
    Returns:
        Deletion response
    """
    return await alert_controller.delete_alert(alert_id)


@app.post("/alerts/{alert_id}/activate", response_model=StandardResponse)
async def set_alert_active(alert_id: str, request: ToggleAlertRequest):
    """
    Enable or disable an alert.
    
    Args:
        alert_id: The alert definition ID
        request: Toggle request with enabled flag
        
    Returns:
        Set active response
    """
    return await alert_controller.set_alert_active(alert_id, request.enabled)


# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content=exc.detail
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "success": False
        }
    )


# Startup and shutdown events
@app.on_event("startup")
async def startup_event():
    """Application startup event."""
    port = os.getenv("PORT", "8000")
    region = os.getenv("CORALOGIX_REGION", "us1")
    api_key_configured = bool(os.getenv("CORALOGIX_API_KEY"))
    
    logger.info(f"🚀 Coralogix Alerts API Server starting on port {port}")
    logger.info(f"📡 Environment: {os.getenv('ENV', 'development')}")
    logger.info(f"🌍 Region: {region}")
    logger.info(f"🔑 API Key configured: {'Yes' if api_key_configured else 'No'}")
    logger.info(f"📖 API Documentation: http://localhost:{port}/docs")
    
    if not api_key_configured:
        logger.warning("⚠️  WARNING: CORALOGIX_API_KEY environment variable is not set!")


@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown event."""
    logger.info("Shutting down Coralogix Alerts API Server")
    alert_controller.close()


if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", "8000"))
    host = os.getenv("HOST", "0.0.0.0")
    
    uvicorn.run(
        "app:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )

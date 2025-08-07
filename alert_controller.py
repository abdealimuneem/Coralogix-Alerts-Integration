"""
Alert Controller for handling HTTP requests and responses.

This module provides the HTTP request handling layer for the Coralogix Alerts API,
converting HTTP requests to gRPC calls and formatting responses.
"""

import logging
from typing import Dict, Any, Optional
from fastapi import HTTPException
from coralogix_client import CoralogixClient

logger = logging.getLogger(__name__)


class AlertController:
    """Controller for alert routes and business logic."""
    
    def __init__(self):
        """Initialize the alert controller with Coralogix client."""
        self.coralogix_client = CoralogixClient()
        logger.info("AlertController initialized")
    
    async def health_check(self) -> Dict[str, Any]:
        """
        Health check endpoint to verify service status.
        
        Returns:
            Health status information
        """
        try:
            connection_test = await self.coralogix_client.test_connection()
            service_info = self.coralogix_client.get_service_info()
            
            return {
                "status": "healthy",
                "timestamp": "2023-12-01T12:00:00Z",  # In real app, use datetime.utcnow()
                "service": "Coralogix Alerts API",
                "version": "1.0.0",
                "connection": connection_test,
                "service_info": service_info
            }
        except Exception as error:
            logger.error(f"Health check failed: {error}")
            raise HTTPException(
                status_code=500,
                detail={
                    "status": "unhealthy",
                    "timestamp": "2023-12-01T12:00:00Z",
                    "error": str(error)
                }
            )
    
    async def create_alert(self, alert_def_body: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a new alert definition.
        
        Args:
            alert_def_body: Alert definition request body
            
        Returns:
            Created alert response
            
        Raises:
            HTTPException: If validation fails or creation errors occur
        """
        try:
            # Basic validation: ensure mandatory fields exist
            if not alert_def_body.get("alert_def_properties"):
                raise HTTPException(
                    status_code=400,
                    detail="Missing required field: alert_def_properties"
                )
            
            props = alert_def_body["alert_def_properties"]
            
            # Validate required fields
            if not props.get("name") or not props["name"].get("value"):
                raise HTTPException(
                    status_code=400,
                    detail="Missing required field: name.value"
                )
            
            if not props.get("type"):
                raise HTTPException(
                    status_code=400,
                    detail="Missing required field: type"
                )
            
            if not props.get("priority"):
                raise HTTPException(
                    status_code=400,
                    detail="Missing required field: priority"
                )
            
            # Call Coralogix gRPC client
            result = await self.coralogix_client.create_alert_def(props)
            
            return {
                "success": True,
                "data": result,
                "message": "Alert created successfully"
            }
            
        except HTTPException:
            # Re-raise HTTP exceptions as-is
            raise
        except Exception as err:
            logger.error(f"Error creating alert: {err}")
            
            # Handle different types of errors
            if hasattr(err, 'code'):
                # gRPC error
                status_code = self._grpc_code_to_http_status(err.code)
                detail = {
                    "error": str(err),
                    "grpc_code": err.code,
                    "success": False
                }
            else:
                # General error
                status_code = 500
                detail = {
                    "error": "Internal server error",
                    "message": str(err),
                    "success": False
                }
            
            raise HTTPException(status_code=status_code, detail=detail)
    
    async def get_alert(self, alert_id: str) -> Dict[str, Any]:
        """
        Retrieve an alert definition by ID.
        
        Args:
            alert_id: The alert definition ID
            
        Returns:
            Alert definition response
        """
        try:
            if not alert_id:
                raise HTTPException(
                    status_code=400,
                    detail="Alert ID is required"
                )
            
            result = await self.coralogix_client.get_alert_def(alert_id)
            
            return {
                "success": True,
                "data": result,
                "message": "Alert retrieved successfully"
            }
            
        except HTTPException:
            raise
        except Exception as err:
            logger.error(f"Error getting alert: {err}")
            
            if hasattr(err, 'code'):
                status_code = self._grpc_code_to_http_status(err.code)
                detail = {
                    "error": str(err),
                    "grpc_code": err.code,
                    "success": False
                }
            else:
                status_code = 500
                detail = {
                    "error": "Internal server error",
                    "message": str(err),
                    "success": False
                }
            
            raise HTTPException(status_code=status_code, detail=detail)
    
    async def get_alert_by_version(self, version_id: str) -> Dict[str, Any]:
        """
        Retrieve an alert definition by version ID.
        
        Args:
            version_id: The alert version ID
            
        Returns:
            Alert definition response
        """
        try:
            if not version_id:
                raise HTTPException(
                    status_code=400,
                    detail="Version ID is required"
                )
            
            result = await self.coralogix_client.get_alert_def_by_version_id(version_id)
            
            return {
                "success": True,
                "data": result,
                "message": "Alert retrieved successfully"
            }
            
        except HTTPException:
            raise
        except Exception as err:
            logger.error(f"Error getting alert by version: {err}")
            
            if hasattr(err, 'code'):
                status_code = self._grpc_code_to_http_status(err.code)
                detail = {
                    "error": str(err),
                    "grpc_code": err.code,
                    "success": False
                }
            else:
                status_code = 500
                detail = {
                    "error": "Internal server error",
                    "message": str(err),
                    "success": False
                }
            
            raise HTTPException(status_code=status_code, detail=detail)
    
    async def list_alerts(
        self,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        **filters
    ) -> Dict[str, Any]:
        """
        List alert definitions with optional filtering and pagination.
        
        Args:
            page_size: Number of alerts per page
            page_token: Pagination token
            **filters: Additional filter parameters
            
        Returns:
            List of alert definitions
        """
        try:
            # Build pagination object
            pagination = {}
            if page_size is not None:
                pagination["page_size"] = {"value": page_size}
            if page_token:
                pagination["page_token"] = {"value": page_token}
            
            # Build query filter object (simplified for now)
            query_filter = {}
            # Add filter logic here based on your needs
            
            result = await self.coralogix_client.list_alert_defs(
                query_filter if query_filter else None,
                pagination if pagination else None
            )
            
            return {
                "success": True,
                "data": result,
                "message": "Alerts listed successfully"
            }
            
        except Exception as err:
            logger.error(f"Error listing alerts: {err}")
            
            if hasattr(err, 'code'):
                status_code = self._grpc_code_to_http_status(err.code)
                detail = {
                    "error": str(err),
                    "grpc_code": err.code,
                    "success": False
                }
            else:
                status_code = 500
                detail = {
                    "error": "Internal server error",
                    "message": str(err),
                    "success": False
                }
            
            raise HTTPException(status_code=status_code, detail=detail)
    
    async def update_alert(self, alert_id: str, alert_def_properties: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update an existing alert definition.
        
        Args:
            alert_id: The alert definition ID
            alert_def_properties: Updated alert properties
            
        Returns:
            Updated alert response
        """
        try:
            if not alert_id:
                raise HTTPException(
                    status_code=400,
                    detail="Alert ID is required"
                )
            
            if not alert_def_properties:
                raise HTTPException(
                    status_code=400,
                    detail="Alert definition properties are required"
                )
            
            result = await self.coralogix_client.replace_alert_def(alert_id, alert_def_properties)
            
            return {
                "success": True,
                "data": result,
                "message": "Alert updated successfully"
            }
            
        except HTTPException:
            raise
        except Exception as err:
            logger.error(f"Error updating alert: {err}")
            
            if hasattr(err, 'code'):
                status_code = self._grpc_code_to_http_status(err.code)
                detail = {
                    "error": str(err),
                    "grpc_code": err.code,
                    "success": False
                }
            else:
                status_code = 500
                detail = {
                    "error": "Internal server error",
                    "message": str(err),
                    "success": False
                }
            
            raise HTTPException(status_code=status_code, detail=detail)
    
    async def delete_alert(self, alert_id: str) -> Dict[str, Any]:
        """
        Delete an alert definition.
        
        Args:
            alert_id: The alert definition ID
            
        Returns:
            Deletion response
        """
        try:
            if not alert_id:
                raise HTTPException(
                    status_code=400,
                    detail="Alert ID is required"
                )
            
            result = await self.coralogix_client.delete_alert_def(alert_id)
            
            return {
                "success": True,
                "data": result,
                "message": "Alert deleted successfully"
            }
            
        except HTTPException:
            raise
        except Exception as err:
            logger.error(f"Error deleting alert: {err}")
            
            if hasattr(err, 'code'):
                status_code = self._grpc_code_to_http_status(err.code)
                detail = {
                    "error": str(err),
                    "grpc_code": err.code,
                    "success": False
                }
            else:
                status_code = 500
                detail = {
                    "error": "Internal server error",
                    "message": str(err),
                    "success": False
                }
            
            raise HTTPException(status_code=status_code, detail=detail)
    
    async def set_alert_active(self, alert_id: str, active: bool) -> Dict[str, Any]:
        """
        Enable or disable an alert.
        
        Args:
            alert_id: The alert definition ID
            active: Whether to enable or disable the alert
            
        Returns:
            Set active response
        """
        try:
            if not alert_id:
                raise HTTPException(
                    status_code=400,
                    detail="Alert ID is required"
                )
            
            result = await self.coralogix_client.set_active_alert_def(alert_id, active)
            
            return {
                "success": True,
                "data": result,
                "message": f"Alert {'enabled' if active else 'disabled'} successfully"
            }
            
        except HTTPException:
            raise
        except Exception as err:
            logger.error(f"Error setting alert active state: {err}")
            
            if hasattr(err, 'code'):
                status_code = self._grpc_code_to_http_status(err.code)
                detail = {
                    "error": str(err),
                    "grpc_code": err.code,
                    "success": False
                }
            else:
                status_code = 500
                detail = {
                    "error": "Internal server error",
                    "message": str(err),
                    "success": False
                }
            
            raise HTTPException(status_code=status_code, detail=detail)
    
    async def download_alerts(self) -> Dict[str, Any]:
        """
        Download all accessible alerts as a stream.
        
        Returns:
            Downloaded alerts response
        """
        try:
            result = await self.coralogix_client.download_alerts()
            
            return {
                "success": True,
                "data": result,
                "message": "Alerts downloaded successfully"
            }
            
        except Exception as err:
            logger.error(f"Error downloading alerts: {err}")
            
            if hasattr(err, 'code'):
                status_code = self._grpc_code_to_http_status(err.code)
                detail = {
                    "error": str(err),
                    "grpc_code": err.code,
                    "success": False
                }
            else:
                status_code = 500
                detail = {
                    "error": "Internal server error",
                    "message": str(err),
                    "success": False
                }
            
            raise HTTPException(status_code=status_code, detail=detail)
    
    def _grpc_code_to_http_status(self, grpc_code) -> int:
        """
        Convert gRPC status codes to HTTP status codes.
        
        Args:
            grpc_code: gRPC status code
            
        Returns:
            HTTP status code
        """
        # This is a simplified mapping - extend as needed
        grpc_to_http_map = {
            0: 200,   # OK
            1: 499,   # CANCELLED
            2: 500,   # UNKNOWN
            3: 400,   # INVALID_ARGUMENT
            4: 504,   # DEADLINE_EXCEEDED
            5: 404,   # NOT_FOUND
            6: 409,   # ALREADY_EXISTS
            7: 403,   # PERMISSION_DENIED
            8: 429,   # RESOURCE_EXHAUSTED
            9: 400,   # FAILED_PRECONDITION
            10: 409,  # ABORTED
            11: 400,  # OUT_OF_RANGE
            12: 501,  # UNIMPLEMENTED
            13: 500,  # INTERNAL
            14: 503,  # UNAVAILABLE
            15: 500,  # DATA_LOSS
            16: 401,  # UNAUTHENTICATED
        }
        
        if hasattr(grpc_code, 'value'):
            code_value = grpc_code.value[0]
        elif isinstance(grpc_code, int):
            code_value = grpc_code
        else:
            code_value = 500
        
        return grpc_to_http_map.get(code_value, 500)
    
    def close(self):
        """Close the controller and cleanup resources."""
        if self.coralogix_client:
            self.coralogix_client.close()
            logger.info("AlertController closed")


# Create a singleton instance
alert_controller = AlertController()

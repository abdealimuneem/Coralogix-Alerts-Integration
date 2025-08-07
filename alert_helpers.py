"""
Alert Creation Helper and Examples for Coralogix Alerts API.

This module provides utility classes and functions for creating properly formatted
alert definitions that match the Coralogix API schema.
"""

from enum import Enum
from typing import Dict, Any, Optional, List
import logging

logger = logging.getLogger(__name__)


class AlertDefType(Enum):
    """Alert types available in Coralogix."""
    LOGS_IMMEDIATE = "ALERT_DEF_TYPE_LOGS_IMMEDIATE_OR_UNSPECIFIED"
    LOGS_THRESHOLD = "ALERT_DEF_TYPE_LOGS_THRESHOLD"
    LOGS_ANOMALY = "ALERT_DEF_TYPE_LOGS_ANOMALY"
    LOGS_RATIO_THRESHOLD = "ALERT_DEF_TYPE_LOGS_RATIO_THRESHOLD"
    LOGS_NEW_VALUE = "ALERT_DEF_TYPE_LOGS_NEW_VALUE"
    LOGS_UNIQUE_COUNT = "ALERT_DEF_TYPE_LOGS_UNIQUE_COUNT"
    LOGS_TIME_RELATIVE_THRESHOLD = "ALERT_DEF_TYPE_LOGS_TIME_RELATIVE_THRESHOLD"
    METRIC_THRESHOLD = "ALERT_DEF_TYPE_METRIC_THRESHOLD"
    METRIC_ANOMALY = "ALERT_DEF_TYPE_METRIC_ANOMALY"
    TRACING_IMMEDIATE = "ALERT_DEF_TYPE_TRACING_IMMEDIATE"
    TRACING_THRESHOLD = "ALERT_DEF_TYPE_TRACING_THRESHOLD"
    FLOW = "ALERT_DEF_TYPE_FLOW"
    SLO_THRESHOLD = "ALERT_DEF_TYPE_SLO_THRESHOLD"


class AlertDefPriority(Enum):
    """Alert priorities available in Coralogix."""
    P5 = "ALERT_DEF_PRIORITY_P5_OR_UNSPECIFIED"
    P4 = "ALERT_DEF_PRIORITY_P4"
    P3 = "ALERT_DEF_PRIORITY_P3"
    P2 = "ALERT_DEF_PRIORITY_P2"
    P1 = "ALERT_DEF_PRIORITY_P1"


class LogsTimeWindow(Enum):
    """Time window values for logs alerts."""
    MINUTES_5 = "LOGS_TIME_WINDOW_VALUE_MINUTES_5_OR_UNSPECIFIED"
    MINUTES_10 = "LOGS_TIME_WINDOW_VALUE_MINUTES_10"
    MINUTES_15 = "LOGS_TIME_WINDOW_VALUE_MINUTES_15"
    MINUTES_20 = "LOGS_TIME_WINDOW_VALUE_MINUTES_20"
    MINUTES_30 = "LOGS_TIME_WINDOW_VALUE_MINUTES_30"
    HOUR_1 = "LOGS_TIME_WINDOW_VALUE_HOUR_1"
    HOURS_2 = "LOGS_TIME_WINDOW_VALUE_HOURS_2"
    HOURS_4 = "LOGS_TIME_WINDOW_VALUE_HOURS_4"
    HOURS_6 = "LOGS_TIME_WINDOW_VALUE_HOURS_6"
    HOURS_12 = "LOGS_TIME_WINDOW_VALUE_HOURS_12"
    HOURS_24 = "LOGS_TIME_WINDOW_VALUE_HOURS_24"
    HOURS_36 = "LOGS_TIME_WINDOW_VALUE_HOURS_36"


class ConditionType(Enum):
    """Condition types for threshold alerts."""
    MORE_THAN = "MORE_THAN"
    LESS_THAN = "LESS_THAN"


class AlertDefinitionBuilder:
    """Helper class for creating alert definitions with proper structure."""
    
    @staticmethod
    def create_logs_immediate_alert(
        name: str,
        description: str = "",
        priority: AlertDefPriority = AlertDefPriority.P3,
        lucene_query: str = "*",
        enabled: bool = True
    ) -> Dict[str, Any]:
        """
        Create a basic logs immediate alert.
        
        Args:
            name: Alert name
            description: Alert description
            priority: Alert priority
            lucene_query: Lucene query for log filtering
            enabled: Whether the alert is enabled
            
        Returns:
            Alert definition dictionary
        """
        alert_def = {
            "name": {"value": name},
            "description": {"value": description},
            "enabled": {"value": enabled},
            "priority": priority.value,
            "alert_def_type": AlertDefType.LOGS_IMMEDIATE.value,
            "logs_immediate": {
                "logs_filter": {
                    "simple_filter": {
                        "lucene_query": {"value": lucene_query},
                        "label_filters": {
                            "application_name": [],
                            "subsystem_name": [],
                            "severities": []
                        }
                    }
                },
                "notification_payload_filter": []
            },
            "notification_group": {
                "group_by_fields": [],
                "notifications": []
            }
        }
        
        logger.info(f"Created logs immediate alert definition: {name}")
        return alert_def
    
    @staticmethod
    def create_logs_threshold_alert(
        name: str,
        lucene_query: str,
        threshold: int,
        time_window_minutes: int,
        description: str = "",
        priority: AlertDefPriority = AlertDefPriority.P3,
        condition_type: ConditionType = ConditionType.MORE_THAN,
        enabled: bool = True
    ) -> Dict[str, Any]:
        """
        Create a logs threshold alert.
        
        Args:
            name: Alert name
            lucene_query: Lucene query for log filtering
            threshold: Threshold value for triggering the alert
            time_window_minutes: Time window in minutes
            description: Alert description
            priority: Alert priority
            condition_type: Condition type (MORE_THAN or LESS_THAN)
            enabled: Whether the alert is enabled
            
        Returns:
            Alert definition dictionary
        """
        # Map time window minutes to proper enum values
        time_window_map = {
            5: LogsTimeWindow.MINUTES_5,
            10: LogsTimeWindow.MINUTES_10,
            15: LogsTimeWindow.MINUTES_15,
            20: LogsTimeWindow.MINUTES_20,
            30: LogsTimeWindow.MINUTES_30,
            60: LogsTimeWindow.HOUR_1,
            120: LogsTimeWindow.HOURS_2,
            240: LogsTimeWindow.HOURS_4,
            360: LogsTimeWindow.HOURS_6,
            720: LogsTimeWindow.HOURS_12,
            1440: LogsTimeWindow.HOURS_24,
            2160: LogsTimeWindow.HOURS_36
        }
        
        time_window_value = time_window_map.get(time_window_minutes, LogsTimeWindow.MINUTES_5)
        
        # Map condition type
        condition_type_map = {
            ConditionType.MORE_THAN: "LOGS_THRESHOLD_CONDITION_TYPE_MORE_THAN_OR_UNSPECIFIED",
            ConditionType.LESS_THAN: "LOGS_THRESHOLD_CONDITION_TYPE_LESS_THAN"
        }
        
        alert_def = {
            "name": {"value": name},
            "description": {"value": description},
            "enabled": {"value": enabled},
            "priority": priority.value,
            "type": AlertDefType.LOGS_THRESHOLD.value,
            "type_definition": {
                "logs_threshold": {
                    "logs_filter": {
                        "simple_filter": {
                            "lucene_query": {"value": lucene_query},
                            "label_filters": {
                                "application_name": [],
                                "subsystem_name": [],
                                "severities": []
                            }
                        }
                    },
                    "rules": [{
                        "condition": {
                            "threshold": {"value": threshold},
                            "time_window": {
                                "logs_time_window_specific_value": time_window_value.value
                            },
                            "condition_type": condition_type_map[condition_type]
                        },
                        "override": {
                            "priority": priority.value
                        }
                    }],
                    "notification_payload_filter": []
                }
            },
            "notification_group": {
                "group_by_fields": [],
                "notifications": []
            }
        }
        
        logger.info(f"Created logs threshold alert definition: {name}")
        return alert_def
    
    @staticmethod
    def create_metric_threshold_alert(
        name: str,
        promql_query: str,
        threshold: float,
        time_window_minutes: int,
        description: str = "",
        priority: AlertDefPriority = AlertDefPriority.P3,
        condition_type: ConditionType = ConditionType.MORE_THAN,
        enabled: bool = True
    ) -> Dict[str, Any]:
        """
        Create a metric threshold alert.
        
        Args:
            name: Alert name
            promql_query: PromQL query for metric filtering
            threshold: Threshold value for triggering the alert
            time_window_minutes: Time window in minutes
            description: Alert description
            priority: Alert priority
            condition_type: Condition type (MORE_THAN or LESS_THAN)
            enabled: Whether the alert is enabled
            
        Returns:
            Alert definition dictionary
        """
        condition_type_map = {
            ConditionType.MORE_THAN: "METRIC_THRESHOLD_CONDITION_TYPE_MORE_THAN_OR_UNSPECIFIED",
            ConditionType.LESS_THAN: "METRIC_THRESHOLD_CONDITION_TYPE_LESS_THAN"
        }
        
        alert_def = {
            "name": {"value": name},
            "description": {"value": description},
            "enabled": {"value": enabled},
            "priority": priority.value,
            "type": AlertDefType.METRIC_THRESHOLD.value,
            "type_definition": {
                "metric_threshold": {
                    "metric_filter": {
                        "promql": {"value": promql_query}
                    },
                    "rules": [{
                        "condition": {
                            "threshold": {"value": threshold},
                            "for_over_pct": {"value": 100},
                            "of_the_last": {
                                "metric_time_window_specific_value": f"METRIC_TIME_WINDOW_VALUE_MINUTES_{time_window_minutes}",
                                "type": "metric_time_window_specific_value"
                            },
                            "condition_type": condition_type_map[condition_type]
                        }
                    }],
                    "undetected_values_management": None,
                    "missing_values": {
                        "min_non_null_values_pct": {"value": 100},
                        "missing_values": "min_non_null_values_pct"
                    }
                }
            },
            "notification_group": {
                "group_by_fields": [],
                "notifications": []
            }
        }
        
        logger.info(f"Created metric threshold alert definition: {name}")
        return alert_def


class AlertExamples:
    """Pre-configured alert examples for common use cases."""
    
    @staticmethod
    def error_log_alert() -> Dict[str, Any]:
        """Create a basic error log alert."""
        return AlertDefinitionBuilder.create_logs_threshold_alert(
            name="High Error Rate Alert",
            description="Triggers when error logs exceed threshold",
            priority=AlertDefPriority.P2,
            lucene_query='level:"error"',
            threshold=50,
            time_window_minutes=5,
            condition_type=ConditionType.MORE_THAN
        )
    
    @staticmethod
    def high_cpu_alert() -> Dict[str, Any]:
        """Create a high CPU usage alert."""
        return AlertDefinitionBuilder.create_metric_threshold_alert(
            name="High CPU Usage",
            description="CPU usage above 90%",
            priority=AlertDefPriority.P1,
            promql_query="avg(cpu_usage_percentage) by (instance)",
            threshold=90.0,
            time_window_minutes=10,
            condition_type=ConditionType.MORE_THAN
        )
    
    @staticmethod
    def critical_error_alert() -> Dict[str, Any]:
        """Create an immediate critical error alert."""
        return AlertDefinitionBuilder.create_logs_immediate_alert(
            name="Critical Error Alert",
            description="Immediate alert for critical errors",
            priority=AlertDefPriority.P1,
            lucene_query='level:"critical" OR level:"fatal"'
        )


def get_alert_field_definitions() -> Dict[str, Any]:
    """
    Get comprehensive field definitions for creating alerts.
    
    Returns:
        Dictionary containing all possible fields and their descriptions
    """
    return {
        "required_fields": {
            "name": {
                "type": "string",
                "description": "Alert name (required)",
                "example": "High Error Rate Alert",
                "format": {"value": "string"}
            },
            "type": {
                "type": "enum",
                "description": "Alert type (required)",
                "values": [e.value for e in AlertDefType],
                "example": "ALERT_DEF_TYPE_LOGS_THRESHOLD"
            },
            "priority": {
                "type": "enum",
                "description": "Alert priority (required)",
                "values": [e.value for e in AlertDefPriority],
                "example": "ALERT_DEF_PRIORITY_P3"
            }
        },
        "optional_fields": {
            "description": {
                "type": "string",
                "description": "Alert description",
                "example": "Monitors error rate across applications",
                "format": {"value": "string"}
            },
            "enabled": {
                "type": "boolean",
                "description": "Whether alert is enabled",
                "default": True,
                "format": {"value": True}
            }
        },
        "logs_immediate_fields": {
            "lucene_query": {
                "type": "string",
                "description": "Lucene query for log filtering",
                "example": 'level:"error"',
                "format": {"value": "string"}
            }
        },
        "logs_threshold_fields": {
            "lucene_query": {
                "type": "string",
                "description": "Lucene query for log filtering",
                "example": 'level:"error"',
                "format": {"value": "string"}
            },
            "threshold": {
                "type": "integer",
                "description": "Threshold count for triggering alert",
                "example": 50,
                "format": {"value": 50}
            },
            "time_window_minutes": {
                "type": "integer",
                "description": "Time window in minutes",
                "values": [5, 10, 15, 20, 30, 60, 120, 240, 360, 720, 1440, 2160],
                "example": 5
            },
            "condition_type": {
                "type": "enum",
                "description": "Threshold condition",
                "values": ["MORE_THAN", "LESS_THAN"],
                "example": "MORE_THAN"
            }
        },
        "metric_threshold_fields": {
            "promql_query": {
                "type": "string",
                "description": "PromQL query for metric filtering",
                "example": "avg(cpu_usage_percentage) by (instance)",
                "format": {"value": "string"}
            },
            "threshold": {
                "type": "float",
                "description": "Threshold value for triggering alert",
                "example": 90.0,
                "format": {"value": 90.0}
            },
            "time_window_minutes": {
                "type": "integer",
                "description": "Time window in minutes",
                "example": 10
            },
            "condition_type": {
                "type": "enum",
                "description": "Threshold condition",
                "values": ["MORE_THAN", "LESS_THAN"],
                "example": "MORE_THAN"
            }
        },
        "notification_fields": {
            "notification_group": {
                "type": "object",
                "description": "Notification configuration",
                "structure": {
                    "group_by_fields": {
                        "type": "array",
                        "description": "Fields to group notifications by",
                        "example": []
                    },
                    "notifications": {
                        "type": "array",
                        "description": "List of notification destinations",
                        "example": []
                    }
                }
            }
        },
        "examples": {
            "logs_immediate": AlertExamples.critical_error_alert(),
            "logs_threshold": AlertExamples.error_log_alert(),
            "metric_threshold": AlertExamples.high_cpu_alert()
        }
    }


# Log available alert types and priorities on import
logger.info("Alert creation helpers ready!")
logger.info(f"Available alert types: {[e.name for e in AlertDefType]}")
logger.info(f"Available priorities: {[e.name for e in AlertDefPriority]}")

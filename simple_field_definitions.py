"""
Simplified field definitions demo.

This script shows the complete field definitions needed for creating
Coralogix alerts via the Python API.
"""

import json
from enum import Enum
from typing import Dict, Any


class AlertDefType(str, Enum):
    """Alert definition types supported by Coralogix API v3."""
    LOGS_IMMEDIATE = "ALERT_DEF_TYPE_LOGS_IMMEDIATE_OR_UNSPECIFIED"
    LOGS_THRESHOLD = "ALERT_DEF_TYPE_LOGS_THRESHOLD"
    METRIC_THRESHOLD = "ALERT_DEF_TYPE_METRIC_THRESHOLD"
    LOGS_ANOMALY = "ALERT_DEF_TYPE_LOGS_ANOMALY"
    METRIC_ANOMALY = "ALERT_DEF_TYPE_METRIC_ANOMALY"
    TRACING_IMMEDIATE = "ALERT_DEF_TYPE_TRACING_IMMEDIATE"
    TRACING_THRESHOLD = "ALERT_DEF_TYPE_TRACING_THRESHOLD"


class AlertDefPriority(str, Enum):
    """Alert priority levels."""
    P1 = "ALERT_DEF_PRIORITY_P1"  # Critical
    P2 = "ALERT_DEF_PRIORITY_P2"  # High
    P3 = "ALERT_DEF_PRIORITY_P3"  # Medium (default)
    P4 = "ALERT_DEF_PRIORITY_P4"  # Low
    P5 = "ALERT_DEF_PRIORITY_P5"  # Lowest


def get_complete_field_definitions():
    """Get complete field definitions for all alert types."""
    return {
        "required_base_fields": {
            "name": {
                "type": "object",
                "structure": {"value": "string"},
                "description": "Alert name - must be unique",
                "example": {"value": "Critical System Alert"},
                "required": True
            },
            "priority": {
                "type": "enum",
                "values": [p.value for p in AlertDefPriority],
                "description": "Alert priority (P1=Critical, P5=Lowest)",
                "example": AlertDefPriority.P3.value,
                "required": True
            },
            "alert_def_type": {
                "type": "enum", 
                "values": [t.value for t in AlertDefType],
                "description": "Type of alert to create",
                "example": AlertDefType.LOGS_IMMEDIATE.value,
                "required": True
            },
            "enabled": {
                "type": "object",
                "structure": {"value": "boolean"},
                "description": "Whether alert is enabled",
                "example": {"value": True},
                "required": False,
                "default": {"value": True}
            },
            "description": {
                "type": "object",
                "structure": {"value": "string"},
                "description": "Alert description",
                "example": {"value": "Alert for critical system errors"},
                "required": False
            }
        },
        
        "alert_type_configurations": {
            "LOGS_IMMEDIATE": {
                "description": "Immediate alert on log events",
                "type_definition_structure": {
                    "logs_immediate": {
                        "logs_filter": {
                            "simple_filter": {
                                "lucene_query": {"value": "string"},
                                "label_filters": {
                                    "application_name": ["string"],
                                    "subsystem_name": ["string"],
                                    "severities": ["string"]
                                }
                            }
                        },
                        "notification_payload_filter": ["string"]
                    }
                }
            },
            "LOGS_THRESHOLD": {
                "description": "Threshold-based log alerts",
                "type_definition_structure": {
                    "logs_threshold": {
                        "logs_filter": {
                            "simple_filter": {
                                "lucene_query": {"value": "string"},
                                "label_filters": {
                                    "application_name": ["string"],
                                    "subsystem_name": ["string"],
                                    "severities": ["string"]
                                }
                            }
                        },
                        "rules": [{
                            "condition": {
                                "threshold": {"value": "number"},
                                "time_window": {
                                    "logs_time_window_specific_value": "enum"
                                },
                                "condition_type": "enum"
                            }
                        }]
                    }
                }
            },
            "METRIC_THRESHOLD": {
                "description": "Threshold-based metric alerts",
                "type_definition_structure": {
                    "metric_threshold": {
                        "promql_query": {"value": "string"},
                        "rules": [{
                            "condition": {
                                "threshold": {"value": "number"},
                                "time_window": {
                                    "metric_time_window_specific_value": "enum"
                                },
                                "condition_type": "enum"
                            }
                        }]
                    }
                }
            }
        },
        
        "time_windows": {
            "logs": [
                "LOGS_TIME_WINDOW_VALUE_MINUTES_5",
                "LOGS_TIME_WINDOW_VALUE_MINUTES_10",
                "LOGS_TIME_WINDOW_VALUE_MINUTES_15",
                "LOGS_TIME_WINDOW_VALUE_MINUTES_30",
                "LOGS_TIME_WINDOW_VALUE_HOURS_1",
                "LOGS_TIME_WINDOW_VALUE_HOURS_2",
                "LOGS_TIME_WINDOW_VALUE_HOURS_4",
                "LOGS_TIME_WINDOW_VALUE_HOURS_12",
                "LOGS_TIME_WINDOW_VALUE_HOURS_24"
            ],
            "metrics": [
                "METRIC_TIME_WINDOW_VALUE_MINUTES_1",
                "METRIC_TIME_WINDOW_VALUE_MINUTES_5",
                "METRIC_TIME_WINDOW_VALUE_MINUTES_10",
                "METRIC_TIME_WINDOW_VALUE_MINUTES_15",
                "METRIC_TIME_WINDOW_VALUE_MINUTES_30",
                "METRIC_TIME_WINDOW_VALUE_HOURS_1",
                "METRIC_TIME_WINDOW_VALUE_HOURS_2",
                "METRIC_TIME_WINDOW_VALUE_HOURS_4",
                "METRIC_TIME_WINDOW_VALUE_HOURS_12",
                "METRIC_TIME_WINDOW_VALUE_HOURS_24"
            ]
        },
        
        "condition_types": {
            "logs": [
                "LOGS_THRESHOLD_CONDITION_TYPE_MORE_THAN_OR_UNSPECIFIED",
                "LOGS_THRESHOLD_CONDITION_TYPE_LESS_THAN",
                "LOGS_THRESHOLD_CONDITION_TYPE_MORE_THAN_USUAL",
                "LOGS_THRESHOLD_CONDITION_TYPE_LESS_THAN_USUAL"
            ],
            "metrics": [
                "METRIC_THRESHOLD_CONDITION_TYPE_MORE_THAN_OR_UNSPECIFIED",
                "METRIC_THRESHOLD_CONDITION_TYPE_LESS_THAN",
                "METRIC_THRESHOLD_CONDITION_TYPE_MORE_THAN_USUAL",
                "METRIC_THRESHOLD_CONDITION_TYPE_LESS_THAN_USUAL"
            ]
        }
    }


def get_complete_alert_examples():
    """Get complete, ready-to-use alert examples."""
    return {
        "logs_immediate_critical": {
            "name": {"value": "Critical System Errors"},
            "description": {"value": "Immediate alert for critical system failures"},
            "enabled": {"value": True},
            "priority": "ALERT_DEF_PRIORITY_P1",
            "alert_def_type": "ALERT_DEF_TYPE_LOGS_IMMEDIATE_OR_UNSPECIFIED",
            "type_definition": {
                "logs_immediate": {
                    "logs_filter": {
                        "simple_filter": {
                            "lucene_query": {"value": 'level:"critical" OR level:"fatal"'},
                            "label_filters": {
                                "application_name": [],
                                "subsystem_name": [],
                                "severities": []
                            }
                        }
                    },
                    "notification_payload_filter": ["message", "stack_trace"]
                }
            },
            "notification_group": {
                "group_by_fields": ["application"],
                "notifications": []
            }
        },
        
        "logs_threshold_error_rate": {
            "name": {"value": "High Error Rate Alert"},
            "description": {"value": "Alert when error count exceeds 50 in 10 minutes"},
            "enabled": {"value": True},
            "priority": "ALERT_DEF_PRIORITY_P2",
            "alert_def_type": "ALERT_DEF_TYPE_LOGS_THRESHOLD",
            "type_definition": {
                "logs_threshold": {
                    "logs_filter": {
                        "simple_filter": {
                            "lucene_query": {"value": 'level:"error"'},
                            "label_filters": {
                                "application_name": [],
                                "subsystem_name": [],
                                "severities": []
                            }
                        }
                    },
                    "rules": [{
                        "condition": {
                            "threshold": {"value": 50},
                            "time_window": {
                                "logs_time_window_specific_value": "LOGS_TIME_WINDOW_VALUE_MINUTES_10"
                            },
                            "condition_type": "LOGS_THRESHOLD_CONDITION_TYPE_MORE_THAN_OR_UNSPECIFIED"
                        }
                    }]
                }
            },
            "notification_group": {
                "group_by_fields": ["application"],
                "notifications": []
            }
        },
        
        "metric_threshold_cpu": {
            "name": {"value": "High CPU Usage Alert"},
            "description": {"value": "Alert when CPU usage exceeds 85% for 5 minutes"},
            "enabled": {"value": True},
            "priority": "ALERT_DEF_PRIORITY_P2",
            "alert_def_type": "ALERT_DEF_TYPE_METRIC_THRESHOLD",
            "type_definition": {
                "metric_threshold": {
                    "promql_query": {"value": "avg(cpu_usage_percentage) by (instance)"},
                    "rules": [{
                        "condition": {
                            "threshold": {"value": 85.0},
                            "time_window": {
                                "metric_time_window_specific_value": "METRIC_TIME_WINDOW_VALUE_MINUTES_5"
                            },
                            "condition_type": "METRIC_THRESHOLD_CONDITION_TYPE_MORE_THAN_OR_UNSPECIFIED"
                        }
                    }]
                }
            },
            "notification_group": {
                "group_by_fields": ["instance"],
                "notifications": []
            }
        }
    }


def print_field_documentation():
    """Print comprehensive field documentation."""
    print("=" * 100)
    print("CORALOGIX ALERTS API v3 - COMPLETE FIELD REFERENCE")
    print("Converted from TypeScript to Python")
    print("=" * 100)
    print()
    
    definitions = get_complete_field_definitions()
    
    # Required base fields
    print("📋 REQUIRED BASE FIELDS")
    print("-" * 50)
    for name, info in definitions["required_base_fields"].items():
        print(f"• {name.upper()}")
        print(f"  Type: {info['type']}")
        print(f"  Required: {info.get('required', False)}")
        print(f"  Description: {info['description']}")
        if 'values' in info:
            print(f"  Values: {info['values'][:3]}... (and more)")
        print(f"  Example: {json.dumps(info['example'], indent=4)}")
        print()
    
    # Alert types
    print("🎯 ALERT TYPES & CONFIGURATIONS")
    print("-" * 50)
    for alert_type, config in definitions["alert_type_configurations"].items():
        print(f"• {alert_type}")
        print(f"  Description: {config['description']}")
        print(f"  Structure: {json.dumps(config['type_definition_structure'], indent=2)}")
        print()
    
    # Time windows
    print("⏰ TIME WINDOWS")
    print("-" * 50)
    for category, windows in definitions["time_windows"].items():
        print(f"• {category.upper()}:")
        for window in windows[:5]:
            print(f"  - {window}")
        print(f"  ... and {len(windows) - 5} more")
        print()
    
    # Condition types
    print("📊 CONDITION TYPES")
    print("-" * 50)
    for category, conditions in definitions["condition_types"].items():
        print(f"• {category.upper()}:")
        for condition in conditions:
            print(f"  - {condition}")
        print()
    
    # Complete examples
    print("🚀 COMPLETE ALERT EXAMPLES")
    print("-" * 50)
    examples = get_complete_alert_examples()
    for name, example in examples.items():
        print(f"• {name.upper()}")
        print(f"  Name: {example['name']['value']}")
        print(f"  Type: {example['alert_def_type']}")
        print(f"  Priority: {example['priority']}")
        print("  Complete JSON:")
        print(json.dumps(example, indent=2))
        print()
    
    print("=" * 100)
    print("🔗 USAGE INSTRUCTIONS:")
    print("1. Set environment variables: CORALOGIX_API_KEY, CORALOGIX_REGION")
    print("2. Import CoralogixClient from coralogix_client.py")
    print("3. Use the complete examples above as alert_def_properties")
    print("4. Call client.create_alert_def(alert_def_properties)")
    print()
    print("📚 Additional Resources:")
    print("• Coralogix API Docs: https://coralogix.com/docs/alerts-rules-tags-api/")
    print("• gRPC API Reference: https://coralogix.com/docs/alerts-grpc-api/")
    print("=" * 100)


if __name__ == "__main__":
    print_field_documentation()

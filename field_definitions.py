"""
Comprehensive Field Definitions for Coralogix Alerts API

This document provides detailed information about all the fields required and optional
for creating different types of alerts using the Coralogix Alerts Python API.
"""

from alert_helpers import get_alert_field_definitions
import json


def print_field_definitions():
    """Print comprehensive field definitions in a readable format."""
    
    print("=" * 80)
    print("CORALOGIX ALERTS API - FIELD DEFINITIONS")
    print("=" * 80)
    print()
    
    definitions = get_alert_field_definitions()
    
    # Required Fields
    print("📋 REQUIRED FIELDS (All Alert Types)")
    print("-" * 50)
    for field_name, field_info in definitions["required_fields"].items():
        print(f"• {field_name.upper()}:")
        print(f"  Type: {field_info['type']}")
        print(f"  Description: {field_info['description']}")
        print(f"  Example: {field_info['example']}")
        if 'values' in field_info:
            print(f"  Allowed Values: {field_info['values'][:3]}... (see enum definitions)")
        print()
    
    # Optional Fields
    print("🔧 OPTIONAL FIELDS (All Alert Types)")
    print("-" * 50)
    for field_name, field_info in definitions["optional_fields"].items():
        print(f"• {field_name.upper()}:")
        print(f"  Type: {field_info['type']}")
        print(f"  Description: {field_info['description']}")
        if 'default' in field_info:
            print(f"  Default: {field_info['default']}")
        if 'example' in field_info:
            print(f"  Example: {field_info['example']}")
        print()
    
    # Logs Immediate Fields
    print("🚨 LOGS IMMEDIATE ALERT FIELDS")
    print("-" * 50)
    print("For alerts that trigger immediately when matching logs are found.")
    print()
    for field_name, field_info in definitions["logs_immediate_fields"].items():
        print(f"• {field_name.upper()}:")
        print(f"  Type: {field_info['type']}")
        print(f"  Description: {field_info['description']}")
        print(f"  Example: {field_info['example']}")
        print()
    
    # Logs Threshold Fields
    print("📊 LOGS THRESHOLD ALERT FIELDS")
    print("-" * 50)
    print("For alerts that trigger when log count exceeds/falls below a threshold.")
    print()
    for field_name, field_info in definitions["logs_threshold_fields"].items():
        print(f"• {field_name.upper()}:")
        print(f"  Type: {field_info['type']}")
        print(f"  Description: {field_info['description']}")
        print(f"  Example: {field_info['example']}")
        if 'values' in field_info:
            print(f"  Allowed Values: {field_info['values']}")
        print()
    
    # Metric Threshold Fields
    print("📈 METRIC THRESHOLD ALERT FIELDS")
    print("-" * 50)
    print("For alerts based on metric values and thresholds.")
    print()
    for field_name, field_info in definitions["metric_threshold_fields"].items():
        print(f"• {field_name.upper()}:")
        print(f"  Type: {field_info['type']}")
        print(f"  Description: {field_info['description']}")
        print(f"  Example: {field_info['example']}")
        if 'values' in field_info:
            print(f"  Allowed Values: {field_info['values']}")
        print()
    
    # Examples
    print("💡 COMPLETE EXAMPLES")
    print("-" * 50)
    
    print("1. LOGS IMMEDIATE ALERT EXAMPLE:")
    print(json.dumps(definitions["examples"]["logs_immediate"], indent=2))
    print()
    
    print("2. LOGS THRESHOLD ALERT EXAMPLE:")
    print(json.dumps(definitions["examples"]["logs_threshold"], indent=2))
    print()
    
    print("3. METRIC THRESHOLD ALERT EXAMPLE:")
    print(json.dumps(definitions["examples"]["metric_threshold"], indent=2))
    print()


def get_alert_creation_guide():
    """Get a step-by-step guide for creating alerts."""
    
    guide = {
        "step_by_step_guide": {
            "step_1": {
                "title": "Choose Alert Type",
                "description": "Determine what type of alert you need",
                "options": {
                    "LOGS_IMMEDIATE": "Trigger immediately when specific logs appear",
                    "LOGS_THRESHOLD": "Trigger when log count exceeds/falls below threshold",
                    "METRIC_THRESHOLD": "Trigger when metric values exceed/fall below threshold",
                    "LOGS_ANOMALY": "Trigger when log patterns show anomalies",
                    "METRIC_ANOMALY": "Trigger when metric patterns show anomalies"
                }
            },
            "step_2": {
                "title": "Set Basic Properties",
                "required_fields": {
                    "name": "Give your alert a descriptive name",
                    "priority": "Set importance level (P1=Critical, P2=High, P3=Medium, P4=Low, P5=Lowest)",
                    "type": "Alert type from step 1"
                },
                "optional_fields": {
                    "description": "Detailed description of what the alert monitors",
                    "enabled": "Whether the alert is active (default: true)"
                }
            },
            "step_3": {
                "title": "Configure Type-Specific Settings",
                "logs_immediate": {
                    "lucene_query": "Lucene query to match logs (e.g., 'level:error')"
                },
                "logs_threshold": {
                    "lucene_query": "Lucene query to match logs",
                    "threshold": "Number that triggers the alert",
                    "time_window_minutes": "Time period to evaluate (5, 10, 15, 20, 30, 60, 120, 240, 360, 720, 1440, 2160)",
                    "condition_type": "MORE_THAN or LESS_THAN"
                },
                "metric_threshold": {
                    "promql_query": "PromQL query for metrics",
                    "threshold": "Value that triggers the alert",
                    "time_window_minutes": "Time period to evaluate",
                    "condition_type": "MORE_THAN or LESS_THAN"
                }
            },
            "step_4": {
                "title": "Test and Deploy",
                "actions": [
                    "Create the alert using the API",
                    "Verify the alert appears in your Coralogix dashboard",
                    "Test with sample data if possible",
                    "Monitor alert behavior and adjust as needed"
                ]
            }
        },
        "common_use_cases": {
            "error_monitoring": {
                "description": "Monitor application errors",
                "alert_type": "LOGS_THRESHOLD",
                "example_query": 'level:"error"',
                "typical_threshold": 10,
                "time_window": 5,
                "priority": "P2"
            },
            "critical_errors": {
                "description": "Immediate notification for critical issues",
                "alert_type": "LOGS_IMMEDIATE",
                "example_query": 'level:"critical" OR level:"fatal"',
                "priority": "P1"
            },
            "high_cpu_usage": {
                "description": "Monitor CPU usage across instances",
                "alert_type": "METRIC_THRESHOLD",
                "example_query": "avg(cpu_usage_percentage) by (instance)",
                "typical_threshold": 85.0,
                "time_window": 10,
                "priority": "P2"
            },
            "memory_usage": {
                "description": "Monitor memory consumption",
                "alert_type": "METRIC_THRESHOLD",
                "example_query": "avg(memory_usage_percentage) by (instance)",
                "typical_threshold": 90.0,
                "time_window": 15,
                "priority": "P3"
            },
            "disk_space": {
                "description": "Monitor disk space usage",
                "alert_type": "METRIC_THRESHOLD",
                "example_query": "avg(disk_usage_percentage) by (instance)",
                "typical_threshold": 80.0,
                "time_window": 30,
                "priority": "P3"
            },
            "response_time": {
                "description": "Monitor API response times",
                "alert_type": "METRIC_THRESHOLD",
                "example_query": "avg(http_request_duration_seconds) by (endpoint)",
                "typical_threshold": 2.0,
                "time_window": 5,
                "priority": "P2"
            },
            "low_log_volume": {
                "description": "Alert when log volume drops (system health)",
                "alert_type": "LOGS_THRESHOLD",
                "example_query": "*",
                "typical_threshold": 100,
                "time_window": 10,
                "condition_type": "LESS_THAN",
                "priority": "P3"
            }
        },
        "best_practices": {
            "naming_conventions": [
                "Use descriptive names that indicate what is being monitored",
                "Include environment information if applicable (prod, staging)",
                "Use consistent naming patterns across your organization"
            ],
            "priority_guidelines": [
                "P1: System down, critical business impact, immediate action required",
                "P2: Major functionality affected, action required within hours",
                "P3: Minor issues, can be addressed during business hours",
                "P4: Enhancement requests, low priority fixes",
                "P5: Nice-to-have improvements"
            ],
            "threshold_tuning": [
                "Start with conservative thresholds and adjust based on historical data",
                "Consider normal business patterns (traffic spikes, batch jobs)",
                "Use different thresholds for different time periods if needed",
                "Monitor alert frequency to avoid alert fatigue"
            ],
            "query_optimization": [
                "Use specific field filters to reduce noise",
                "Test queries in Coralogix explore before creating alerts",
                "Consider using aggregations for better performance",
                "Document complex queries for future reference"
            ]
        },
        "troubleshooting": {
            "common_issues": {
                "alert_not_triggering": [
                    "Verify the Lucene/PromQL query returns expected results",
                    "Check if the threshold is appropriate for your data",
                    "Ensure the time window is sufficient",
                    "Confirm the alert is enabled"
                ],
                "too_many_alerts": [
                    "Increase threshold values",
                    "Add more specific filters to the query",
                    "Increase the time window",
                    "Consider using anomaly detection instead"
                ],
                "missing_data": [
                    "Verify data is being ingested into Coralogix",
                    "Check field names in your queries",
                    "Ensure proper data parsing",
                    "Verify timestamp formats"
                ]
            }
        }
    }
    
    return guide


def print_creation_guide():
    """Print the alert creation guide."""
    
    print("=" * 80)
    print("CORALOGIX ALERTS - CREATION GUIDE")
    print("=" * 80)
    print()
    
    guide = get_alert_creation_guide()
    
    # Step-by-step guide
    print("📖 STEP-BY-STEP GUIDE")
    print("-" * 50)
    for step_key, step_info in guide["step_by_step_guide"].items():
        step_num = step_key.split("_")[1]
        print(f"STEP {step_num}: {step_info['title']}")
        print(f"Description: {step_info['description']}")
        
        if 'options' in step_info:
            print("Options:")
            for option, desc in step_info['options'].items():
                print(f"  • {option}: {desc}")
        
        if 'required_fields' in step_info:
            print("Required Fields:")
            for field, desc in step_info['required_fields'].items():
                print(f"  • {field}: {desc}")
        
        if 'optional_fields' in step_info:
            print("Optional Fields:")
            for field, desc in step_info['optional_fields'].items():
                print(f"  • {field}: {desc}")
        
        if 'actions' in step_info:
            print("Actions:")
            for action in step_info['actions']:
                print(f"  • {action}")
        
        print()
    
    # Common use cases
    print("🎯 COMMON USE CASES")
    print("-" * 50)
    for use_case, details in guide["common_use_cases"].items():
        print(f"{use_case.upper().replace('_', ' ')}:")
        print(f"  Description: {details['description']}")
        print(f"  Alert Type: {details['alert_type']}")
        if 'example_query' in details:
            print(f"  Example Query: {details['example_query']}")
        if 'typical_threshold' in details:
            print(f"  Typical Threshold: {details['typical_threshold']}")
        if 'time_window' in details:
            print(f"  Time Window: {details['time_window']} minutes")
        print(f"  Priority: {details['priority']}")
        print()
    
    # Best practices
    print("✨ BEST PRACTICES")
    print("-" * 50)
    for category, practices in guide["best_practices"].items():
        print(f"{category.upper().replace('_', ' ')}:")
        for practice in practices:
            print(f"  • {practice}")
        print()


if __name__ == "__main__":
    print_field_definitions()
    print("\n" + "=" * 80 + "\n")
    print_creation_guide()

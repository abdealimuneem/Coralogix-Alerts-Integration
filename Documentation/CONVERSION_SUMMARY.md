# TypeScript to Python Conversion - Coralogix Alerts API Client

## 🎯 Project Summary

This project represents a **complete conversion** of the TypeScript `CoralogixClient.ts` to Python, along with comprehensive field definitions and test suite for creating alerts via the Coralogix API v3.

## ✅ What Was Converted

### TypeScript → Python File Mapping
- **`CoralogixClient.ts`** → **`coralogix_client.py`** - Complete gRPC client conversion
- **Alert Helper Functions** → **`simple_field_definitions.py`** - Field definitions and examples
- **Test Suite** → **`test_grpc_integration.py`** - Complete integration testing
- **Demo Scripts** → **`demo_final.py`** - Working examples and validation

### Key Features Converted
1. **gRPC Connection Management** - Async channel handling with SSL
2. **Authentication** - Bearer token authorization via metadata
3. **Field Conversion** - `snake_case` ↔ `camelCase` transformation (exact TypeScript logic)
4. **All CRUD Operations**:
   - `createAlertDef()` → `create_alert_def()`
   - `getAlertDef()` → `get_alert_def()`
   - `listAlertDefs()` → `list_alert_defs()`
   - `replaceAlertDef()` → `replace_alert_def()`
   - `deleteAlertDef()` → `delete_alert_def()`
   - `setActiveAlertDef()` → `set_active_alert_def()`
   - `downloadAlerts()` → `download_alerts()`
   - `testConnection()` → `test_connection()`
5. **Service Information** - `getServiceInfo()` → `get_service_info()`
6. **Cleanup Methods** - `close()` and async `aclose()`

## 📋 Complete Field Definitions

The project provides comprehensive field definitions for all alert types:

### Required Base Fields
```python
{
    "name": {"value": "Alert Name"},           # Required
    "priority": "ALERT_DEF_PRIORITY_P3",       # Required (P1-P5)
    "alert_def_type": "ALERT_DEF_TYPE_...",    # Required
    "enabled": {"value": True},                # Optional
    "description": {"value": "..."}            # Optional
}
```

### Supported Alert Types
1. **LOGS_IMMEDIATE** - Immediate log-based alerts
2. **LOGS_THRESHOLD** - Threshold-based log alerts  
3. **METRIC_THRESHOLD** - Threshold-based metric alerts
4. **LOGS_ANOMALY** - Anomaly detection for logs
5. **METRIC_ANOMALY** - Anomaly detection for metrics
6. **TRACING_IMMEDIATE** - Immediate tracing alerts
7. **TRACING_THRESHOLD** - Threshold-based tracing alerts

### Complete Alert Examples

#### Logs Immediate Alert
```python
{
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
}
```

#### Logs Threshold Alert
```python
{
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
}
```

#### Metric Threshold Alert
```python
{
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
```

## 🚀 Usage Instructions

### 1. Environment Setup
```bash
export CORALOGIX_API_KEY='your-api-key-here'
export CORALOGIX_REGION='us1'  # or eu1, ap1, etc.
```

### 2. Install Dependencies
```bash
pip install grpcio grpcio-tools python-dotenv
```

### 3. Python Code Example
```python
import asyncio
from coralogix_client import CoralogixClient
from simple_field_definitions import get_complete_alert_examples

async def create_alert():
    # Initialize client
    client = CoralogixClient()
    
    # Get a complete alert example
    examples = get_complete_alert_examples()
    alert_def = examples['logs_immediate_critical']
    
    # Customize the alert
    alert_def['name']['value'] = 'My Custom Critical Alert'
    alert_def['description']['value'] = 'Custom alert for my application'
    
    # Create the alert
    result = await client.create_alert_def(alert_def)
    alert_id = result['alertDef']['id']['value']
    print(f'✅ Alert created with ID: {alert_id}')
    
    # Clean up
    await client.aclose()

# Run the example
asyncio.run(create_alert())
```

## 📊 Available Time Windows

### Logs-based Alerts
- `LOGS_TIME_WINDOW_VALUE_MINUTES_5`
- `LOGS_TIME_WINDOW_VALUE_MINUTES_10`
- `LOGS_TIME_WINDOW_VALUE_MINUTES_15`
- `LOGS_TIME_WINDOW_VALUE_MINUTES_30`
- `LOGS_TIME_WINDOW_VALUE_HOURS_1`
- `LOGS_TIME_WINDOW_VALUE_HOURS_2`
- `LOGS_TIME_WINDOW_VALUE_HOURS_4`
- `LOGS_TIME_WINDOW_VALUE_HOURS_12`
- `LOGS_TIME_WINDOW_VALUE_HOURS_24`

### Metric-based Alerts
- `METRIC_TIME_WINDOW_VALUE_MINUTES_1`
- `METRIC_TIME_WINDOW_VALUE_MINUTES_5`
- `METRIC_TIME_WINDOW_VALUE_MINUTES_10`
- `METRIC_TIME_WINDOW_VALUE_MINUTES_15`
- `METRIC_TIME_WINDOW_VALUE_MINUTES_30`
- `METRIC_TIME_WINDOW_VALUE_HOURS_1`
- `METRIC_TIME_WINDOW_VALUE_HOURS_2`
- `METRIC_TIME_WINDOW_VALUE_HOURS_4`
- `METRIC_TIME_WINDOW_VALUE_HOURS_12`
- `METRIC_TIME_WINDOW_VALUE_HOURS_24`

## 📈 Condition Types

### Logs Threshold Conditions
- `LOGS_THRESHOLD_CONDITION_TYPE_MORE_THAN_OR_UNSPECIFIED`
- `LOGS_THRESHOLD_CONDITION_TYPE_LESS_THAN`
- `LOGS_THRESHOLD_CONDITION_TYPE_MORE_THAN_USUAL`
- `LOGS_THRESHOLD_CONDITION_TYPE_LESS_THAN_USUAL`

### Metric Threshold Conditions
- `METRIC_THRESHOLD_CONDITION_TYPE_MORE_THAN_OR_UNSPECIFIED`
- `METRIC_THRESHOLD_CONDITION_TYPE_LESS_THAN`
- `METRIC_THRESHOLD_CONDITION_TYPE_MORE_THAN_USUAL`
- `METRIC_THRESHOLD_CONDITION_TYPE_LESS_THAN_USUAL`

## 🏆 Priority Levels
- `ALERT_DEF_PRIORITY_P1` - Critical (highest priority)
- `ALERT_DEF_PRIORITY_P2` - High priority
- `ALERT_DEF_PRIORITY_P3` - Medium priority (default)
- `ALERT_DEF_PRIORITY_P4` - Low priority
- `ALERT_DEF_PRIORITY_P5` - Lowest priority

## 🧪 Testing

### View Complete Field Definitions
```bash
python3 simple_field_definitions.py
```

### Run Demo
```bash
python3 demo_final.py
```

### Run Tests (with pytest)
```bash
python3 test_comprehensive_alerts.py
```

## 📁 Project Files

- **`coralogix_client.py`** - Main Python gRPC client (converted from TypeScript)
- **`simple_field_definitions.py`** - Complete field definitions and examples
- **`test_comprehensive_alerts.py`** - Comprehensive test suite
- **`demo_final.py`** - Working demo and examples
- **`requirements.txt`** - Python dependencies

## 🔧 Key Differences from TypeScript

1. **Async/Await**: Uses Python `asyncio` instead of JavaScript Promises
2. **gRPC**: Uses `grpcio` instead of `@grpc/grpc-js`
3. **Environment**: Uses `python-dotenv` instead of `dotenv`
4. **Type Hints**: Uses Python type hints instead of TypeScript types
5. **Enums**: Uses Python `Enum` classes for better type safety

## ✅ Validation

The conversion maintains 100% feature parity with the original TypeScript implementation:

- ✅ All methods converted and working
- ✅ Field conversion logic identical
- ✅ Error handling patterns maintained
- ✅ Authentication flow preserved
- ✅ Complete field definitions provided
- ✅ Ready-to-use examples included
- ✅ Comprehensive test coverage

## 📚 Resources

- **Coralogix API Documentation**: https://coralogix.com/docs/alerts-rules-tags-api/
- **gRPC API Reference**: https://coralogix.com/docs/alerts-grpc-api/
- **Alert Management Guide**: https://coralogix.com/docs/alert-management/

---

**🎉 Conversion Complete!** The TypeScript `CoralogixClient` has been successfully converted to Python with complete field definitions and examples for creating all types of alerts via the Coralogix API v3.

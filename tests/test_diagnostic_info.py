# test_diagnostic_info.py

from dataclasses import dataclass
from enum import Enum

import pytest
from custom_python_logger import get_logger

from python_custom_exceptions import (
    BaseCustomException,
    DiagnosticInfo,
    UnsupportedExceptions,
    WrongUsageException,
)

logger = get_logger(project_name="custom_exceptions_test")


class DiagnosticInfoTest(DiagnosticInfo):
    error_code: int
    message: str
    timestamp: str


class DiagnosticInfoNested(DiagnosticInfo):
    error: dict
    context: dict


def test_diagnostic_info_basic_usage():
    """Test basic usage of DiagnosticInfo as a dictionary"""
    diagnostic_info = DiagnosticInfoTest(
        error_code=404,
        message="Not found",
        timestamp="2023-10-01T12:00:00Z"
    )

    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Test message",
        diagnostic_info=diagnostic_info,
    )

    assert exception.diagnostic_info == diagnostic_info
    assert exception.diagnostic_info["error_code"] == 404
    assert exception.diagnostic_info["message"] == "Not found"


def test_diagnostic_info_empty_dict():
    """Test DiagnosticInfo with empty dictionary"""
    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Test message",
        diagnostic_info={}
    )

    assert exception.diagnostic_info == {}


def test_diagnostic_info_none():
    """Test DiagnosticInfo with None value"""
    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Test message",
        diagnostic_info=None
    )

    assert exception.diagnostic_info == {}


def test_diagnostic_info_nested_structure():
    """Test DiagnosticInfo with nested dictionary structure"""
    diagnostic_info = DiagnosticInfoNested(
        error={
            "code": 500,
            "type": "Internal Server Error",
            "details": {
                "component": "database",
                "operation": "query"
            },
        },
        context={
            "user_id": 12345,
            "session_id": "abc123"
        },
    )

    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Complex error",
        diagnostic_info=diagnostic_info,
    )

    assert exception.diagnostic_info["error"]["code"] == 500
    assert exception.diagnostic_info["context"]["user_id"] == 12345


def test_diagnostic_info_with_dataclass():
    """Test DiagnosticInfo with dataclass object"""

    @dataclass
    class ErrorDetails:
        code: int
        message: str
        component: str

    error_details = ErrorDetails(code=400, message="Bad Request", component="api")

    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Dataclass test",
        diagnostic_info=error_details,
    )

    # The dataclass should be converted to dict
    assert exception.diagnostic_info == {
        "code": 400,
        "message": "Bad Request",
        "component": "api",
    }


def test_diagnostic_info_with_mixed_types():
    """Test DiagnosticInfo with various data types"""
    diagnostic_info = {
        "string": "test",
        "integer": 42,
        "float": 3.14,
        "boolean": True,
        "list": [1, 2, 3],
        "tuple": (1, 2, 3),
        "set": {1, 2, 3},
        "none": None,
    }

    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Mixed types test",
        diagnostic_info=diagnostic_info,
    )

    assert exception.diagnostic_info["string"] == "test"
    assert exception.diagnostic_info["integer"] == 42
    assert exception.diagnostic_info["float"] == 3.14
    assert exception.diagnostic_info["boolean"] is True
    assert exception.diagnostic_info["list"] == [1, 2, 3]
    assert exception.diagnostic_info["tuple"] == (1, 2, 3)
    assert exception.diagnostic_info["set"] == {1, 2, 3}
    assert exception.diagnostic_info["none"] is None


def test_diagnostic_info_serialization_in_str():
    """Test that DiagnosticInfo is properly serialized in exception string representation"""
    diagnostic_info = {"error_code": 500, "component": "database"}

    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Serialization test",
        diagnostic_info=diagnostic_info,
    )

    str_repr = str(exception)
    assert "error_code" in str_repr
    assert "500" in str_repr
    assert "component" in str_repr
    assert "database" in str_repr


def test_diagnostic_info_in_existing_exceptions():
    """Test DiagnosticInfo usage in existing exception classes"""
    # Test with UnsupportedExceptions
    with pytest.raises(UnsupportedExceptions) as exc_info:
        raise UnsupportedExceptions(
            unsupported_subject="FeatureX",
            diagnostic_info={"feature_id": "X123", "version": "2.0"},
        )

    assert exc_info.value.diagnostic_info["feature_id"] == "X123"
    assert exc_info.value.diagnostic_info["version"] == "2.0"

    # Test with WrongUsageException
    with pytest.raises(WrongUsageException) as exc_info:
        raise WrongUsageException(
            message="Invalid parameter",
            diagnostic_info={"param_name": "user_id", "expected_type": "int"},
        )

    assert exc_info.value.diagnostic_info["param_name"] == "user_id"
    assert exc_info.value.diagnostic_info["expected_type"] == "int"


def test_diagnostic_info_type_annotation():
    """Test that DiagnosticInfo can be properly typed"""

    def create_diagnostic_info() -> dict:
        return {"timestamp": "2023-01-01T00:00:00Z", "request_id": "req-123"}

    diagnostic_info = create_diagnostic_info()
    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Type annotation test",
        diagnostic_info=diagnostic_info,
    )

    assert exception.diagnostic_info["timestamp"] == "2023-01-01T00:00:00Z"
    assert exception.diagnostic_info["request_id"] == "req-123"


def test_diagnostic_info_edge_cases():
    """Test DiagnosticInfo with edge cases"""
    # Empty string keys
    diagnostic_info = {"": "empty key", "normal_key": "normal value"}

    exception = BaseCustomException(
        message_with_marking_dynamic_variables="Edge case test",
        diagnostic_info=diagnostic_info,
    )

    assert exception.diagnostic_info[""] == "empty key"
    assert exception.diagnostic_info["normal_key"] == "normal value"

    # Very long values
    long_string = "x" * 1000
    diagnostic_info_long = {"long_value": long_string}

    exception_long = BaseCustomException(
        message_with_marking_dynamic_variables="Long value test",
        diagnostic_info=diagnostic_info_long,
    )

    assert exception_long.diagnostic_info["long_value"] == long_string

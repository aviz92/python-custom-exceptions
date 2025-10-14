from python_custom_exceptions.base_custom_exception import BaseCustomException, DiagnosticInfo, serialize_data
from python_custom_exceptions.connection_exceptions import ConnectionException
from python_custom_exceptions.general_exceptions import (
    ComparisonException,
    ExistAfterOperationException,
    IsExistException,
    IsNotExistException,
    NonAllowedEventException,
    NotExistAfterOperationException,
    NotOperationalException,
    OperationException,
    TimedExecutionException,
    UnexpectedlySucceededOperationException,
    UnsupportedExceptions,
    WrongUsageException,
)
from python_custom_exceptions.os_exceptions import UnsupportedOSExceptions

__all__ = [
    "BaseCustomException",
    "DiagnosticInfo",
    "serialize_data",
    "ConnectionException",
    "ComparisonException",
    "ExistAfterOperationException",
    "IsExistException",
    "IsNotExistException",
    "NonAllowedEventException",
    "NotExistAfterOperationException",
    "NotOperationalException",
    "OperationException",
    "TimedExecutionException",
    "UnexpectedlySucceededOperationException",
    "UnsupportedExceptions",
    "WrongUsageException",
    "UnsupportedOSExceptions",
]

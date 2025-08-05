from python_custom_exceptions.base_custom_exception import BaseCustomException, DiagnosticInfo, serialize_data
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
from python_custom_exceptions.connection_exceptions import ConnectionException


__all__ = [
    "BaseCustomException",
    "DiagnosticInfo",
    "serialize_data",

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
    "ConnectionException",
]

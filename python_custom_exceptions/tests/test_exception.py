# test_custom_exceptions.py

import pytest
from custom_python_logger import get_logger

from python_custom_exceptions import (
    ComparisonException,
    ExistAfterOperationException,
    NonAllowedEventException,
    NotExistAfterOperationException,
    NotOperationalException,
    OperationException,
    TimedExecutionException,
    UnexpectedlySucceededOperationException,
    UnsupportedExceptions,
    WrongUsageException,
    UnsupportedOSExceptions,
    ConnectionException
)

logger = get_logger(project_name='custom_exceptions_test')


def test_unsupported_exceptions():
    with pytest.raises(UnsupportedExceptions) as exc_info:
        raise UnsupportedExceptions(
            unsupported_subject="FeatureX",
            diagnostic_info={"code": 123}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_wrong_usage_exception():
    with pytest.raises(WrongUsageException) as exc_info:
        raise WrongUsageException(
            message="bad call",
            diagnostic_info={"hint": "use method X"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_comparison_exception():
    with pytest.raises(ComparisonException) as exc_info:
        raise ComparisonException(
            subject="value",
            expected_value="42",
            actual_value="43",
            diagnostic_info={"context": "comparison test"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_timed_execution_exception():
    with pytest.raises(TimedExecutionException) as exc_info:
        raise TimedExecutionException(
            operation="fetch_data",
            timeout=30,
            diagnostic_info={"timeout_code": "T30"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_operation_exception():
    with pytest.raises(OperationException) as exc_info:
        raise OperationException(
            operation="save file",
            diagnostic_info={"reason": "disk full"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_not_operational_exception():
    with pytest.raises(NotOperationalException) as exc_info:
        raise NotOperationalException(
            subject="ServiceX",
            diagnostic_info={"uptime": "0s"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_exist_after_operation_exception():
    with pytest.raises(ExistAfterOperationException) as exc_info:
        raise ExistAfterOperationException(
            subject="file.txt",
            operation="delete",
            diagnostic_info={"path": "/tmp"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_not_exist_after_operation_exception():
    with pytest.raises(NotExistAfterOperationException) as exc_info:
        raise NotExistAfterOperationException(
            subject="folder",
            operation="create",
            diagnostic_info={"path": "/tmp/folder"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_unexpectedly_succeeded_operation_exception():
    with pytest.raises(UnexpectedlySucceededOperationException) as exc_info:
        raise UnexpectedlySucceededOperationException(
            operation="fail_test",
            diagnostic_info={"status": "success"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_non_allowed_event_exception_with_level():
    with pytest.raises(NonAllowedEventException) as exc_info:
        raise NonAllowedEventException(
            level="ERROR",
            diagnostic_info={"event": "unauthorized"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_non_allowed_event_exception_without_level():
    with pytest.raises(NonAllowedEventException) as exc_info:
        raise NonAllowedEventException(
            diagnostic_info={"event": "unauthorized"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_unsupported_os_exceptions():
    with pytest.raises(UnsupportedOSExceptions) as exc_info:
        raise UnsupportedOSExceptions(
            os_name="Solaris",
            diagnostic_info={"os_version": "11.4"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_connection_exception():
    with pytest.raises(ConnectionException) as exc_info:
        raise ConnectionException(
            host="Database",
            message='Connection failed',
            diagnostic_info={"host": "db.example.com"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa


def test_connection_exception_without_message():
    with pytest.raises(ConnectionException) as exc_info:
        raise ConnectionException(
            host="Database",
            diagnostic_info={"host": "db.example.com"}
        )
    logger.info(f'\n{exc_info.value}')  # noqa

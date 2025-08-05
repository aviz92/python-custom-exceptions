from typing import Optional

from python_custom_exceptions import BaseCustomException, DiagnosticInfo


class UnsupportedExceptions(BaseCustomException):
    def __init__(
            self,
            unsupported_subject: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'{unsupported_subject} is unsupported'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class WrongUsageException(BaseCustomException):
    def __init__(
            self,
            message: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'Wrong usage: {message}'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class ComparisonException(BaseCustomException):
    def __init__(
            self,
            expected_value: str,
            actual_value: str,
            subject: Optional[str] = None,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        if subject:
            message = f'Expected {subject} to be [{expected_value}], but got [{actual_value}]'
        else:
            message = f'Expected [{expected_value}], but got [{actual_value}]'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class TimedExecutionException(BaseCustomException):
    def __init__(
            self,
            operation: str,
            timeout: str | int,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'Operation {operation} did not succeed within [{timeout}] seconds'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class IsExistException(BaseCustomException):
    def __init__(
            self,
            subject: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'[{subject}] is exists'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class IsNotExistException(BaseCustomException):
    def __init__(
            self,
            subject: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'[{subject}] is not exists'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class OperationException(BaseCustomException):
    def __init__(
            self,
            operation: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'Operation {operation} failed'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class NotOperationalException(BaseCustomException):
    def __init__(
            self,
            subject: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'{subject} is not Operational'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class ExistAfterOperationException(BaseCustomException):
    def __init__(
            self,
            subject: str,
            operation: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'{subject} exists after trying to {operation}'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class NotExistAfterOperationException(BaseCustomException):
    def __init__(
            self,
            subject: str,
            operation: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'{subject} does not exist after trying to {operation}'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class UnexpectedlySucceededOperationException(BaseCustomException):
    def __init__(
            self,
            operation: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'Operation {operation} unexpectedly succeeded'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class NonAllowedEventException(BaseCustomException):
    def __init__(
            self,
            level: Optional[str] = None,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = \
            f'Non allowed {level} event occurred during test' if level else 'Non allowed event occurred during test'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )

from python_custom_exceptions.base_custom_exception import BaseCustomException, DiagnosticInfo


class OperationException(BaseCustomException):
    def __init__(
        self,
        operation: str,
        diagnostic_info: dict | DiagnosticInfo | None = None,
    ) -> None:
        message = f"Operation {operation} failed"
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class NotOperationalException(BaseCustomException):
    def __init__(
        self,
        subject: str,
        diagnostic_info: dict | DiagnosticInfo | None = None,
    ) -> None:
        message = f"{subject} is not Operational"
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


class UnexpectedlySucceededOperationException(BaseCustomException):
    def __init__(
        self,
        operation: str,
        diagnostic_info: dict | DiagnosticInfo | None = None,
    ) -> None:
        message = f"Operation {operation} unexpectedly succeeded"
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )

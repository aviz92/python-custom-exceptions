from python_custom_exceptions.base_custom_exception import BaseCustomException, DiagnosticInfo


class TimedExecutionException(BaseCustomException):
    def __init__(
        self,
        operation: str,
        timeout: str | int,
        diagnostic_info: dict | DiagnosticInfo | None = None,
    ) -> None:
        message = f"Operation {operation} did not succeed within [{timeout}] seconds"
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )

from python_custom_exceptions.base_custom_exception import BaseCustomException, DiagnosticInfo


class WrongUsageException(BaseCustomException):
    def __init__(
        self,
        message: str,
        diagnostic_info: dict | DiagnosticInfo | None = None,
    ) -> None:
        message = f"Wrong usage: {message}"
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )

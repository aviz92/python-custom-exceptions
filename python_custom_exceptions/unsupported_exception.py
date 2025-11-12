from python_custom_exceptions.base_custom_exception import BaseCustomException, DiagnosticInfo


class UnsupportedExceptions(BaseCustomException):
    def __init__(
        self,
        unsupported_subject: str,
        diagnostic_info: dict | DiagnosticInfo | None = None,
    ) -> None:
        message = f"{unsupported_subject} is unsupported"
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )


from python_custom_exceptions.base_custom_exception import BaseCustomException, DiagnosticInfo


class UnsupportedOSExceptions(BaseCustomException):
    def __init__(
        self,
        os_name: str,
        diagnostic_info: dict | DiagnosticInfo | None = None,
    ) -> None:
        message = f'Unsupported OS: ["{os_name}"]'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )

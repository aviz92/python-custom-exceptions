from typing import Optional

from python_custom_exceptions import BaseCustomException, DiagnosticInfo


class UnsupportedOSExceptions(BaseCustomException):
    def __init__(
            self,
            os_name: str,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = f'Unsupported OS: ["{os_name}"]'
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )

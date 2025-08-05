from typing import Optional

from python_custom_exceptions import BaseCustomException, DiagnosticInfo


class ConnectionException(BaseCustomException):
    def __init__(
            self,
            host: Optional[str],
            message: Optional[str] = None,
            diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        message = (
            f'Connection failed: Unable to establish a connection to the remote host ["{host}"]. '
            f'Please check your credentials, network status, and host availability.'
        ) if not message else message

        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )

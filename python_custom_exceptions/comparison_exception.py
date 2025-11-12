from python_custom_exceptions.base_custom_exception import BaseCustomException, DiagnosticInfo


class ComparisonException(BaseCustomException):
    def __init__(
        self,
        expected_value: int,
        actual_value: int,
        subject: str | None = None,
        diagnostic_info: dict | DiagnosticInfo | None = None,
    ) -> None:
        message = (
            f"Expected {subject} to be [{expected_value}], but got [{actual_value}]"
            if subject
            else f"Expected [{expected_value}], but got [{actual_value}]"
        )
        super().__init__(
            message_with_marking_dynamic_variables=message,
            diagnostic_info=diagnostic_info,
        )

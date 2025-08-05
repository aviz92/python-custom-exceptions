import json
from dataclasses import is_dataclass
from enum import Enum, StrEnum
from json import dumps
from typing import Optional, TypedDict


class DiagnosticInfo(TypedDict): ...


def serializeserialize_data_data(obj):
    if isinstance(obj, (Enum, StrEnum)):
        return obj.value
    if is_dataclass(obj):
        return obj.__dict__
    if isinstance(obj, Enum):
        return obj.value
    # if isinstance(obj, set):
    #     return list(obj)
    # if isinstance(obj, tuple):
    #     return list(obj)
    raise TypeError(f"Type {type(obj)} not serializable")


def get_full_exception_message(content: dict) -> str:
    return (
        f'{content["message"]}\n\nCustom Exception Raised!\n'
        f'{dumps(content, indent=4, sort_keys=False, default=str)}'
    )


class BaseCustomException(Exception):
    def __init__(
        self,
        message_with_marking_dynamic_variables: str,
        diagnostic_info: Optional[dict | DiagnosticInfo] = None,
    ):
        if is_dataclass(diagnostic_info):
            diagnostic_info = diagnostic_info.__dict__
        # diagnostic_info = json.loads(json.dumps(diagnostic_info, default=serialize_data))

        self.exception_type = type(self).__name__
        self.message = message_with_marking_dynamic_variables
        self.diagnostic_info = diagnostic_info or {}

    def __str__(self):
        exception_content = {
            'exception_type': self.exception_type,
            'message': self.message,
            'diagnostic_info': self.diagnostic_info,
        }
        # return get_full_exception_message(exception_content)
        return dumps(exception_content, indent=4, sort_keys=False, default=str)

    def __repr__(self):
        return self.__str__()


if __name__ == '__main__':
    be_ins = BaseCustomException(
        message_with_marking_dynamic_variables='This is a test message with dynamic variables: [var1, var2]',
        diagnostic_info={'key': 'value'},
    )

    print(be_ins.__str__())

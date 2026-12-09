from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputRunSearch(str, Enum):
    """Response format."""

    JSON = "json"
    HTML = "html"

    __str__ = str.__str__


OutputRunSearchOrStr: TypeAlias = Annotated[OutputRunSearch | str, open_enum_validator(OutputRunSearch)]

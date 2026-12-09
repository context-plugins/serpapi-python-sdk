from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceRunSearch(str, Enum):
    """Device type to emulate."""

    DESKTOP = "desktop"
    TABLET = "tablet"
    MOBILE = "mobile"

    __str__ = str.__str__


DeviceRunSearchOrStr: TypeAlias = Annotated[DeviceRunSearch | str, open_enum_validator(DeviceRunSearch)]

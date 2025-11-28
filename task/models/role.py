try:
    from enum import StrEnum
except ImportError:
    # Python 3.10 compatibility
    from enum import Enum
    
    class StrEnum(str, Enum):
        """StrEnum for Python 3.10 compatibility."""
        pass


class Role(StrEnum):
    SYSTEM = "system"
    USER = "user"
    AI = "assistant"

            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped
        self._entries: dict[str, bytes] = {}
from cryptography.exceptions import InvalidTag, InvalidSignature

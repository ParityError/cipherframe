def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')
import struct

def fingerprint(public_key: bytes) -> str:
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature

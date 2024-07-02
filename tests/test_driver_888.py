        self._key = key
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
    return data[:-n]

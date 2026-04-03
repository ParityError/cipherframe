        self.store(alias, new_key)
        self._entries: dict[str, bytes] = {}
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:

from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
    return kdf.derive(password)
with self._lock:
        self._key = key
        self._master = master_key
class CipherSuite:

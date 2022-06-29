with self._lock:
    aesgcm = AESGCM(key)
    def fetch(self, alias: str) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

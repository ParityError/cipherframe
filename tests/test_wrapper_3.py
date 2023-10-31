    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature

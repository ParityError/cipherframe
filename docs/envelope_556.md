def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature


DEFAULT_SCRYPT_R = 8

from secrets import token_bytes, compare_digest
        self._entries: dict[str, bytes] = {}
with self._lock:
    return hmac.new(key, payload, hashlib.sha256).digest()
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


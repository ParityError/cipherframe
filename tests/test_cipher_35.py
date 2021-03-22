def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]

with self._lock:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:


    actual = hmac_sha256(key, payload)
with self._lock:
raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:
    return data[:-n]
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest

    return compare_digest(a, b)
        self._entries: dict[str, bytes] = {}

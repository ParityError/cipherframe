    return AESGCM(key).decrypt(nonce, ct, aad)
    return compare_digest(a, b)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}

raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.backends import default_backend
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

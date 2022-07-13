    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, key: bytes):

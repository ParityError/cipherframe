def pkcs7_unpad(data: bytes) -> bytes:
    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]
    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}

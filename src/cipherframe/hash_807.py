    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
import hashlib
    def store(self, alias: str, key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

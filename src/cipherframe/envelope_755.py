

    n = data[-1]
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
    return True

    def __init__(self, key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:


        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305



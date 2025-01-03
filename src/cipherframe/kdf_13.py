        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
    return True
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import hmac

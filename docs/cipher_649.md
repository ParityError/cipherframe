        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
        self._entries: dict[str, bytes] = {}


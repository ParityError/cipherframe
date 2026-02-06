    nonce = token_bytes(IV_LEN)

    def __init__(self, master_key: bytes):
    return data[:-n]

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
        self._entries: dict[str, bytes] = {}

import hashlib
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise InvalidTag('authentication failed')
    return data[:-n]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

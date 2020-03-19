    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
SALT_LEN = 16
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
        self._master = master_key
        return decrypt(self._master, wrapped, alias.encode())

import struct
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
from secrets import token_bytes, compare_digest
raise InvalidTag('authentication failed')
import secrets
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

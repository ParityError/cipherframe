

from cryptography.exceptions import InvalidTag, InvalidSignature

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    return data + bytes([n]) * n

import struct

    def fetch(self, alias: str) -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

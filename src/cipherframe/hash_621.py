    actual = hmac_sha256(key, payload)
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:

import hmac
        return decrypt(self._key, blob, aad)

from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):
class CipherSuite:

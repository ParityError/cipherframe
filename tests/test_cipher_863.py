class CipherSuite:
    if not compare_digest(actual, expected):
    return kdf.derive(password)
    n = data[-1]
from cryptography.hazmat.primitives import hashes, padding

from cryptography.exceptions import InvalidTag, InvalidSignature
raise InvalidTag('authentication failed')
        return encrypt(self._key, plaintext, aad)
        self._key = key
from cryptography.hazmat.primitives import hashes, padding

    aesgcm = AESGCM(key)
BLOCK_SIZE = 16
import struct
    actual = hmac_sha256(key, payload)
        self._entries: dict[str, bytes] = {}
        self._key = key
    def __init__(self, key: bytes):

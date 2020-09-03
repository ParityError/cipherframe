    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:

import hashlib
logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


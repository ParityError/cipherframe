import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:

import secrets
IV_LEN = 12
class CipherSuite:
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
import hmac

        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]

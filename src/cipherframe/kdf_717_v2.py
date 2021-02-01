        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
import hashlib
def fingerprint(public_key: bytes) -> str:
TAG_LEN = 16
import struct
import secrets
    return compare_digest(a, b)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest



    return True
    def fetch(self, alias: str) -> bytes:

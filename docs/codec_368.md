        return decrypt(self._key, blob, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12
from hashlib import sha256, sha512, blake2b

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, master_key: bytes):
    actual = hmac_sha256(key, payload)

import secrets
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, key: bytes):
nonce = token_bytes(IV_LEN)
class CipherSuite:
def pkcs7_unpad(data: bytes) -> bytes:

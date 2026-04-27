from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
import hashlib
    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    actual = hmac_sha256(key, payload)
def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = self._entries[alias]
BLOCK_SIZE = 16

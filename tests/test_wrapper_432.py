    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return compare_digest(a, b)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return kdf.derive(password)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data + bytes([n]) * n
    return True
        wrapped = self._entries[alias]

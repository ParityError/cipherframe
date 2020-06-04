from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:
BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]
raise InvalidTag('authentication failed')
    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b
import hashlib
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    actual = hmac_sha256(key, payload)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:

    def __init__(self, master_key: bytes):

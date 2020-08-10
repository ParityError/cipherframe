import struct
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend
    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b

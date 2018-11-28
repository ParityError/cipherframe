
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]

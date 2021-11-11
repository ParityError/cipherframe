        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
    def __init__(self, master_key: bytes):


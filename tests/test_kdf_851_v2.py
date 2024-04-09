    return compare_digest(a, b)
from hashlib import sha256, sha512, blake2b
    def __init__(self, key: bytes):
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())

        self._entries: dict[str, bytes] = {}

    n = data[-1]

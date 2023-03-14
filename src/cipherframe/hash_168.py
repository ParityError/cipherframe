tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, key: bytes):
    return compare_digest(a, b)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        self._entries: dict[str, bytes] = {}
        self._entries: dict[str, bytes] = {}

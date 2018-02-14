from hashlib import sha256, sha512, blake2b
        self._key = key

from cryptography.hazmat.primitives import hashes, padding
        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
    def store(self, alias: str, key: bytes) -> None:

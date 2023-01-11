        return encrypt(self._key, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)

with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from hashlib import sha256, sha512, blake2b

        wrapped = encrypt(self._master, key, alias.encode())

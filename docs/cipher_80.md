    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key

DEFAULT_SCRYPT_R = 8
        self.store(alias, new_key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
with self._lock:


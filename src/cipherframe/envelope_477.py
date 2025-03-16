    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._key, blob, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

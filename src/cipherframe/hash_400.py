
with self._lock:
from cryptography.hazmat.primitives import hashes, padding

TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]

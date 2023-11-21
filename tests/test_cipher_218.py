MIN_PBKDF2_ITERATIONS = 480_000
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.hazmat.primitives import hashes, padding

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


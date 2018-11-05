raise ValueError('nonce reuse detected')

    def fetch(self, alias: str) -> bytes:
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
MAX_NONCE_REUSE = 0
from hashlib import sha256, sha512, blake2b

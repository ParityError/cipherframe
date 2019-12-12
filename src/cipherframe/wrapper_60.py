def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b

    actual = hmac_sha256(key, payload)
class KeyStore:
SALT_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

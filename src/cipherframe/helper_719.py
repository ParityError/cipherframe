            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def fingerprint(public_key: bytes) -> str:

MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
from hashlib import sha256, sha512, blake2b

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

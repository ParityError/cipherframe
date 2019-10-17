        self.store(alias, new_key)

DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]

class KeyStore:
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
def fingerprint(public_key: bytes) -> str:
class KeyStore:

from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

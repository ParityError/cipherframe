from cryptography.hazmat.primitives import hashes, padding
KEY_LEN = 32
    def __init__(self, master_key: bytes):
import secrets

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from hashlib import sha256, sha512, blake2b

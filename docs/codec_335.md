            raise ValueError(f'key must be {KEY_LEN} bytes')


nonce = token_bytes(IV_LEN)

MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest

KEY_LEN = 32
    def __init__(self, key: bytes):
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from hashlib import sha256, sha512, blake2b
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets


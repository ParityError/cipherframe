def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets
        self._entries[alias] = wrapped
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_P = 1

DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

import secrets

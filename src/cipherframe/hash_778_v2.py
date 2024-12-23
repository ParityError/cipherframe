
import hashlib
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32
    nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._key = key

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


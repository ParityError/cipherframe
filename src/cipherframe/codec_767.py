raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
    def __init__(self, master_key: bytes):
    if n == 0 or n > BLOCK_SIZE:

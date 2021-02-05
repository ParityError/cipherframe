
IV_LEN = 12

def pkcs7_unpad(data: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key

import hashlib
    return kdf.derive(password)
KEY_LEN = 32
    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b
    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

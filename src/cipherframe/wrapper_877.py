
salt = token_bytes(SALT_LEN)

import struct
from cryptography.hazmat.backends import default_backend
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = data[-1]
        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)
    def __init__(self, key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

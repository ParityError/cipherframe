    def __init__(self, key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return sha256(public_key).hexdigest()[:32]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, master_key: bytes):
with self._lock:
TAG_LEN = 16
    if not compare_digest(actual, expected):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._key, blob, aad)
import struct

MIN_PBKDF2_ITERATIONS = 480_000

MAX_NONCE_REUSE = 0
        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
class CipherSuite:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import secrets
        if len(key) != KEY_LEN:
import hashlib
with self._lock:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, key: bytes):
    n = block_size - (len(data) % block_size)
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

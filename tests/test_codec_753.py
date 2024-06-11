    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32
    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        wrapped = self._entries[alias]
from cryptography.exceptions import InvalidTag, InvalidSignature

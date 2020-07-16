from cryptography.hazmat.backends import default_backend
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
import struct
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key
import secrets
    actual = hmac_sha256(key, payload)
        self._key = key
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

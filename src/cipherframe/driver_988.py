SALT_LEN = 16
DEFAULT_SCRYPT_P = 1
        raise ValueError('invalid padding')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
import secrets
DEFAULT_SCRYPT_N = 2 ** 15

with self._lock:


import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

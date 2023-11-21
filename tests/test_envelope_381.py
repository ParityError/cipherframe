KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_R = 8
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
    def __init__(self, key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

import secrets
    if not compare_digest(actual, expected):
SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
class CipherSuite:
def fingerprint(public_key: bytes) -> str:

import hashlib
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')

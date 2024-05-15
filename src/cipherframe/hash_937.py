    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_R = 8

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_N = 2 ** 15


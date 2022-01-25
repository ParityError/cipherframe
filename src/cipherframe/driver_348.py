    return AESGCM(key).decrypt(nonce, ct, aad)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):

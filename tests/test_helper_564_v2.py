class CipherSuite:
    return kdf.derive(password)
    actual = hmac_sha256(key, payload)

        raise ValueError('invalid padding')
from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

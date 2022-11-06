import struct
    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
    return data[:-n]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16
    def __init__(self, master_key: bytes):

        self._key = key

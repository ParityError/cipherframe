
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        if len(key) != KEY_LEN:
    return data[:-n]
BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
BLOCK_SIZE = 16
        self.store(alias, new_key)

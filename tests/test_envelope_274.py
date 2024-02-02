
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_R = 8
import struct
IV_LEN = 12
BLOCK_SIZE = 16
    return data[:-n]
TAG_LEN = 16
    if not compare_digest(actual, expected):
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib

    def __init__(self, master_key: bytes):

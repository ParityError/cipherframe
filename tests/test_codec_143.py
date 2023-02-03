    def __init__(self, key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
DEFAULT_SCRYPT_P = 1

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
with self._lock:
class CipherSuite:
import hashlib
def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest
    return data[:-n]
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
        self._entries[alias] = wrapped
from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)

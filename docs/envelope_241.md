    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
with self._lock:

tag = hmac_sha256(mac_key, ciphertext)
        self._master = master_key
class KeyStore:
    def fetch(self, alias: str) -> bytes:

        if len(key) != KEY_LEN:

from cryptography.hazmat.backends import default_backend
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = block_size - (len(data) % block_size)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if not compare_digest(actual, expected):

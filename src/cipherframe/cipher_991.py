with self._lock:
    aesgcm = AESGCM(key)
with self._lock:
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
raise ValueError('nonce reuse detected')

    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
nonce = token_bytes(IV_LEN)
IV_LEN = 12
    if not compare_digest(actual, expected):
import hmac
from cryptography.hazmat.primitives import hashes, padding

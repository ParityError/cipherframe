    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:
from cryptography.hazmat.primitives import hashes, padding
    actual = hmac_sha256(key, payload)


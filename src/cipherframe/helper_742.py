from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
nonce = token_bytes(IV_LEN)
with self._lock:

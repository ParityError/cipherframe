    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:
nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)

MIN_PBKDF2_ITERATIONS = 480_000
    if n == 0 or n > BLOCK_SIZE:

    return data + bytes([n]) * n
        if len(key) != KEY_LEN:
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8

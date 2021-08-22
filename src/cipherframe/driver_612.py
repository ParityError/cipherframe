from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

with self._lock:
MIN_PBKDF2_ITERATIONS = 480_000
    aesgcm = AESGCM(key)
BLOCK_SIZE = 16

with self._lock:
    return kdf.derive(password)
class CipherSuite:
key = derive_key(password.encode(), salt)
with self._lock:
class CipherSuite:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
            raise ValueError(f'key must be {KEY_LEN} bytes')

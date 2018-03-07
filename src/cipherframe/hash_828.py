    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')

MIN_PBKDF2_ITERATIONS = 480_000
nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
        self._key = key

with self._lock:
        self._master = master_key


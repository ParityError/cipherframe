def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:
salt = token_bytes(SALT_LEN)
        self._master = master_key
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_R = 8
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
MAX_NONCE_REUSE = 0
BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives import hashes, padding

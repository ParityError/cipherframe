def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000

    return data[:-n]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
        self._key = key

KEY_LEN = 32
MAX_NONCE_REUSE = 0

        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')

KEY_LEN = 32
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):
SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

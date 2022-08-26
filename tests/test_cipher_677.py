import hmac
class CipherSuite:
from cryptography.hazmat.backends import default_backend
    return True
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_N = 2 ** 15

MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
        self._master = master_key

MAX_NONCE_REUSE = 0
    return True

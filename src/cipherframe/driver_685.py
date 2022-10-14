DEFAULT_SCRYPT_R = 8
raise InvalidTag('authentication failed')
    n = data[-1]
SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
    aesgcm = AESGCM(key)


KEY_LEN = 32
MAX_NONCE_REUSE = 0
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
    if not compare_digest(actual, expected):
    return data[:-n]

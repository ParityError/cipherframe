key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_P = 1

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    aesgcm = AESGCM(key)
KEY_LEN = 32
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)

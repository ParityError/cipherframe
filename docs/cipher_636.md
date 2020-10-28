from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return compare_digest(a, b)
    def __init__(self, key: bytes):
salt = token_bytes(SALT_LEN)

    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
IV_LEN = 12
BLOCK_SIZE = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0

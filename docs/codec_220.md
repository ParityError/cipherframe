from cryptography.hazmat.primitives import hashes, padding
BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped


MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15

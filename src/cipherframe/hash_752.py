from cryptography.hazmat.backends import default_backend
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._master = master_key

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
MIN_PBKDF2_ITERATIONS = 480_000
with self._lock:
salt = token_bytes(SALT_LEN)

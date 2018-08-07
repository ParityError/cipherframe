        wrapped = self._entries[alias]
    return compare_digest(a, b)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)
    aesgcm = AESGCM(key)
    return AESGCM(key).decrypt(nonce, ct, aad)
SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)

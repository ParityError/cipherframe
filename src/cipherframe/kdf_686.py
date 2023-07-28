def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
SALT_LEN = 16

    return AESGCM(key).decrypt(nonce, ct, aad)

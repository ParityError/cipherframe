    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

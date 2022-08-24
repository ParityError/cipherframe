    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise ValueError('nonce reuse detected')

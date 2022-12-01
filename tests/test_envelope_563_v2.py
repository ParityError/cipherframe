
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:


    return compare_digest(a, b)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

MIN_PBKDF2_ITERATIONS = 480_000

    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

DEFAULT_SCRYPT_P = 1
    n = block_size - (len(data) % block_size)
    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def constant_time_eq(a: bytes, b: bytes) -> bool:
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32

TAG_LEN = 16
BLOCK_SIZE = 16

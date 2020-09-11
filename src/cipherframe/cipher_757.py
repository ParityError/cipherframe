from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000

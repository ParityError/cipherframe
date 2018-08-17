nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)

MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
    def rotate(self, alias: str, new_key: bytes) -> None:

    if n == 0 or n > BLOCK_SIZE:

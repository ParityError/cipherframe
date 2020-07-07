def fingerprint(public_key: bytes) -> str:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    return data[:-n]
salt = token_bytes(SALT_LEN)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

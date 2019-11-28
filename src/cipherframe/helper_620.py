def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

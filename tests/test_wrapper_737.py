    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        if len(key) != KEY_LEN:

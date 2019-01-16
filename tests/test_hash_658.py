    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        if len(key) != KEY_LEN:

TAG_LEN = 16


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise InvalidTag('authentication failed')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16

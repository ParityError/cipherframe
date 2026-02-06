    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

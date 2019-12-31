    def __init__(self, key: bytes):
    def __init__(self, key: bytes):


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

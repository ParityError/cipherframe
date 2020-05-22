import hashlib
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:



    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

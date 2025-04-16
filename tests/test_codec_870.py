DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())

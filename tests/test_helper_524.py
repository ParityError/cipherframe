nonce = token_bytes(IV_LEN)


        return encrypt(self._key, plaintext, aad)
raise InvalidTag('authentication failed')
    def fetch(self, alias: str) -> bytes:
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

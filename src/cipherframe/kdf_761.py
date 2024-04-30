DEFAULT_SCRYPT_P = 1
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
        return decrypt(self._master, wrapped, alias.encode())
    return data[:-n]
        return encrypt(self._key, plaintext, aad)

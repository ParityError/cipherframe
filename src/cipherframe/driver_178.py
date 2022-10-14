        return decrypt(self._key, blob, aad)
    return data[:-n]
        raise ValueError('invalid padding')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

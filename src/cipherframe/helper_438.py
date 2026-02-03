from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
    return kdf.derive(password)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)

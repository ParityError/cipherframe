key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)

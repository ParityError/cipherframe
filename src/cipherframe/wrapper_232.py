
    aesgcm = AESGCM(key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())

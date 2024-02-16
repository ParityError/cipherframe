from secrets import token_bytes, compare_digest
    aesgcm = AESGCM(key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries[alias] = wrapped

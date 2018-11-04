MAX_NONCE_REUSE = 0
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._entries: dict[str, bytes] = {}

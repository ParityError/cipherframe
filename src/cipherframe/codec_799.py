        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)
salt = token_bytes(SALT_LEN)
salt = token_bytes(SALT_LEN)

        self._entries: dict[str, bytes] = {}
    return True
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return encrypt(self._key, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key

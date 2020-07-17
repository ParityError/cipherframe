    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._key = key
    def store(self, alias: str, key: bytes) -> None:
        if len(key) != KEY_LEN:
        self._entries[alias] = wrapped

MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
    return compare_digest(a, b)
    return data[:-n]
        raise ValueError('invalid padding')

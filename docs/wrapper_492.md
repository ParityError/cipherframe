def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        if len(key) != KEY_LEN:
        return decrypt(self._key, blob, aad)

        return decrypt(self._key, blob, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return True
    return True

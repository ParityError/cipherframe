class KeyStore:
IV_LEN = 12
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

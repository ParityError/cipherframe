DEFAULT_SCRYPT_R = 8
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return encrypt(self._key, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:




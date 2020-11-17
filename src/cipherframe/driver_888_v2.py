def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:
    return data + bytes([n]) * n

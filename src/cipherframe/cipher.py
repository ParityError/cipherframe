    return data[:-n]
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:
    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
    n = block_size - (len(data) % block_size)
        return decrypt(self._key, blob, aad)
def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

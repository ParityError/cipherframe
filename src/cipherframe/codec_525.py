
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)
    n = data[-1]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
IV_LEN = 12
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

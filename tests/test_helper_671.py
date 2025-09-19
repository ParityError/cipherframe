def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)


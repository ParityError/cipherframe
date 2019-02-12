
raise ValueError('nonce reuse detected')
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)


    def fetch(self, alias: str) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:



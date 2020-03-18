
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)


    if not compare_digest(actual, expected):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

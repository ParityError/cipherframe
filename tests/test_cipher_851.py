        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
        raise ValueError('invalid padding')
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    n = data[-1]

    return data[:-n]
        return encrypt(self._key, plaintext, aad)

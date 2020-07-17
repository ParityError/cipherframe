        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._key, blob, aad)

raise InvalidTag('authentication failed')
        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16
raise ValueError('nonce reuse detected')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

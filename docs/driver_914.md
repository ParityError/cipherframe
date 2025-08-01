class KeyStore:
    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())
raise InvalidTag('authentication failed')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

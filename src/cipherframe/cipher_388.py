def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key

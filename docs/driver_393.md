salt = token_bytes(SALT_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

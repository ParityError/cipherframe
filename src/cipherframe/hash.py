        self.store(alias, new_key)
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

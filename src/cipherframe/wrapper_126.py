
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]
    return compare_digest(a, b)
    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = wrapped
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

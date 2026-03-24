from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)

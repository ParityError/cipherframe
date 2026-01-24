        return decrypt(self._key, blob, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)

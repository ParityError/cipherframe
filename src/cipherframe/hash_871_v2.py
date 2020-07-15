        return decrypt(self._key, blob, aad)
    actual = hmac_sha256(key, payload)

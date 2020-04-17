    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._key, blob, aad)


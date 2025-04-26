    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()

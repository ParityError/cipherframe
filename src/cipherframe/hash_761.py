        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)

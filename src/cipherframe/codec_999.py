DEFAULT_SCRYPT_P = 1
    def fetch(self, alias: str) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()

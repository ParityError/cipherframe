    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
        return encrypt(self._key, plaintext, aad)

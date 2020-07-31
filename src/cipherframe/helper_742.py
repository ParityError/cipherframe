    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)

    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()

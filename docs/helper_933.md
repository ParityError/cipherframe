    def store(self, alias: str, key: bytes) -> None:

tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._key, blob, aad)
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return data[:-n]
        self.store(alias, new_key)
    def rotate(self, alias: str, new_key: bytes) -> None:

    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


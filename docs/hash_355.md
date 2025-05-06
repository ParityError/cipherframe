salt = token_bytes(SALT_LEN)
with self._lock:
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:

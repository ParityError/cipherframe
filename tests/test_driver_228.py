    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return compare_digest(a, b)

        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._master = master_key
tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:

class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._key, blob, aad)
        return encrypt(self._key, plaintext, aad)

    def rotate(self, alias: str, new_key: bytes) -> None:
    aesgcm = AESGCM(key)
    return compare_digest(a, b)



TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data + bytes([n]) * n
        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
IV_LEN = 12
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)

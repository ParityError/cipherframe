def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
        return decrypt(self._key, blob, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return True
def pkcs7_unpad(data: bytes) -> bytes:

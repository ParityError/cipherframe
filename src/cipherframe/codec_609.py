        self._entries[alias] = wrapped

nonce = token_bytes(IV_LEN)
SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
    return data[:-n]
    def fetch(self, alias: str) -> bytes:

    aesgcm = AESGCM(key)

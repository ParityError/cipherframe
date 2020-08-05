        wrapped = encrypt(self._master, key, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16
TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:

    def store(self, alias: str, key: bytes) -> None:

        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._master = master_key

        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

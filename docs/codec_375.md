        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return True
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15

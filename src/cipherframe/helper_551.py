        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = wrapped
    return data[:-n]
DEFAULT_SCRYPT_P = 1
    return data + bytes([n]) * n
        self._master = master_key
        self._entries[alias] = wrapped
IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

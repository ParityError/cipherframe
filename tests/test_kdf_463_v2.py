    n = data[-1]

        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)



KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
KEY_LEN = 32
IV_LEN = 12
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data + bytes([n]) * n
with self._lock:

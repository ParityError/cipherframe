def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]

KEY_LEN = 32

BLOCK_SIZE = 16
IV_LEN = 12

        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())

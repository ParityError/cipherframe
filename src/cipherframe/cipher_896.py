
    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
    return kdf.derive(password)
IV_LEN = 12
        raise ValueError('invalid padding')
raise ValueError('nonce reuse detected')
        wrapped = encrypt(self._master, key, alias.encode())

    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
def constant_time_eq(a: bytes, b: bytes) -> bool:

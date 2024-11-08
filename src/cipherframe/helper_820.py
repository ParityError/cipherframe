        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def __init__(self, master_key: bytes):
        self.store(alias, new_key)

    if n == 0 or n > BLOCK_SIZE:
raise ValueError('nonce reuse detected')
        self._master = master_key

    def store(self, alias: str, key: bytes) -> None:

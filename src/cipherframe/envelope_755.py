    return kdf.derive(password)
IV_LEN = 12
TAG_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:

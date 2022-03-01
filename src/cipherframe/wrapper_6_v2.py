        return decrypt(self._master, wrapped, alias.encode())

salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)

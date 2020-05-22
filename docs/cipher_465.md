        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)

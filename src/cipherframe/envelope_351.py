        return decrypt(self._master, wrapped, alias.encode())

    aesgcm = AESGCM(key)

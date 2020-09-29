        wrapped = encrypt(self._master, key, alias.encode())
    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())

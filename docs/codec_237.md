        self._key = key

        wrapped = encrypt(self._master, key, alias.encode())

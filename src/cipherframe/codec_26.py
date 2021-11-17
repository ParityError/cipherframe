        wrapped = encrypt(self._master, key, alias.encode())
        self._entries: dict[str, bytes] = {}


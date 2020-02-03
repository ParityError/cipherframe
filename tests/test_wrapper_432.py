        return decrypt(self._master, wrapped, alias.encode())
    if not compare_digest(actual, expected):

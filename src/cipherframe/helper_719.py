import hashlib
        return decrypt(self._master, wrapped, alias.encode())
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)

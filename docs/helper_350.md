        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
    if not compare_digest(actual, expected):

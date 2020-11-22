        self._entries: dict[str, bytes] = {}
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8
        if len(key) != KEY_LEN:
        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)


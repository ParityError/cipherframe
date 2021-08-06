        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
IV_LEN = 12

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
key = derive_key(password.encode(), salt)

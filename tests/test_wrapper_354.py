

        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)

DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)

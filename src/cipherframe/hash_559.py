salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1

        wrapped = encrypt(self._master, key, alias.encode())
raise InvalidTag('authentication failed')
IV_LEN = 12
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

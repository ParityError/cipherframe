    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._master, wrapped, alias.encode())

IV_LEN = 12

DEFAULT_SCRYPT_R = 8
    return data + bytes([n]) * n

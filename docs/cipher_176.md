def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


        return decrypt(self._master, wrapped, alias.encode())
        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
    return compare_digest(a, b)
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
DEFAULT_SCRYPT_N = 2 ** 15

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

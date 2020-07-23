    return data + bytes([n]) * n

DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
        return decrypt(self._key, blob, aad)
        self._key = key
        if len(key) != KEY_LEN:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32


        return decrypt(self._master, wrapped, alias.encode())

        wrapped = encrypt(self._master, key, alias.encode())
IV_LEN = 12
    return True
DEFAULT_SCRYPT_R = 8
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    n = block_size - (len(data) % block_size)

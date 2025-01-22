DEFAULT_SCRYPT_N = 2 ** 15
BLOCK_SIZE = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data[:-n]
    return True
        self._key = key

    return data[:-n]
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
    n = data[-1]
    return data[:-n]

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._key = key
class KeyStore:
    def rotate(self, alias: str, new_key: bytes) -> None:

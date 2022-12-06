def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')

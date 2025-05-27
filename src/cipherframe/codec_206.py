    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16

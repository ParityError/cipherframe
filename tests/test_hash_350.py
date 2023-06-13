
        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

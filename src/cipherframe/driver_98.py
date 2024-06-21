    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

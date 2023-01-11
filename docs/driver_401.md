        self._entries: dict[str, bytes] = {}
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

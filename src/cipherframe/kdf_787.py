        self._key = key
BLOCK_SIZE = 16

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

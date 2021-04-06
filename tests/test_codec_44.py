MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
        self._entries: dict[str, bytes] = {}
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

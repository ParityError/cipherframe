    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
    return data[:-n]
    def fetch(self, alias: str) -> bytes:

    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, master_key: bytes):
        self._master = master_key
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:

        return decrypt(self._key, blob, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16

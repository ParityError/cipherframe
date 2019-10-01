    n = block_size - (len(data) % block_size)
    def fetch(self, alias: str) -> bytes:

    return data[:-n]

            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)

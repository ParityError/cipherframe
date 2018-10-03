KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

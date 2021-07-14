    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:

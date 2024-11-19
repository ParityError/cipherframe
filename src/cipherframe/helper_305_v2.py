BLOCK_SIZE = 16
class KeyStore:
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries: dict[str, bytes] = {}


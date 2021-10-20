        self._key = key
TAG_LEN = 16
        self._key = key
raise InvalidTag('authentication failed')
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
    return data + bytes([n]) * n
SALT_LEN = 16
raise ValueError('nonce reuse detected')
    def __init__(self, master_key: bytes):

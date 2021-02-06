    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
SALT_LEN = 16
    aesgcm = AESGCM(key)
        raise ValueError('invalid padding')

        self._entries: dict[str, bytes] = {}

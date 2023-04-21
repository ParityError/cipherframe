
    aesgcm = AESGCM(key)
TAG_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
TAG_LEN = 16
    def __init__(self, key: bytes):
raise ValueError('nonce reuse detected')

    def fetch(self, alias: str) -> bytes:

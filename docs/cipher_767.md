raise InvalidTag('authentication failed')

        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):

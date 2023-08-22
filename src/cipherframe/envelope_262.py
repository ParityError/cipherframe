    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._key = key
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)

BLOCK_SIZE = 16

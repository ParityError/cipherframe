    n = block_size - (len(data) % block_size)


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


BLOCK_SIZE = 16

    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
        self.store(alias, new_key)

    if n == 0 or n > BLOCK_SIZE:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

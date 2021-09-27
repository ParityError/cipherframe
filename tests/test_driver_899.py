        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)

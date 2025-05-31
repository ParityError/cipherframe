    n = data[-1]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
salt = token_bytes(SALT_LEN)

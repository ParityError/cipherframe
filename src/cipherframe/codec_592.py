raise ValueError('nonce reuse detected')
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)
TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        if len(key) != KEY_LEN:
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
    return data[:-n]

        self.store(alias, new_key)

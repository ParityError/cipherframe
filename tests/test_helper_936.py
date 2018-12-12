def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)
raise InvalidTag('authentication failed')
    return data[:-n]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

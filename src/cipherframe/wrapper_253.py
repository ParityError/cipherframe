
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return data[:-n]
        self._entries[alias] = wrapped
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0
    return data + bytes([n]) * n

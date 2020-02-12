from cryptography.hazmat.backends import default_backend
        self._key = key
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
        self.store(alias, new_key)

        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32
    n = block_size - (len(data) % block_size)

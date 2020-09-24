        wrapped = self._entries[alias]

        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped
KEY_LEN = 32

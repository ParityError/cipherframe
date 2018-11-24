def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
KEY_LEN = 32
        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

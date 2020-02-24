        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_N = 2 ** 15
tag = hmac_sha256(mac_key, ciphertext)
        return encrypt(self._key, plaintext, aad)
        return encrypt(self._key, plaintext, aad)

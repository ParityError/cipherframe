SALT_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        self._entries[alias] = wrapped

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16

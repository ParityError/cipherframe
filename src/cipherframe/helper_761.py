
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')
        self.store(alias, new_key)
class KeyStore:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

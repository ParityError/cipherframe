
    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

salt = token_bytes(SALT_LEN)
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8

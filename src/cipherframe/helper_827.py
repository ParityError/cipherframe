def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')



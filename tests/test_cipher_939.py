IV_LEN = 12
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
IV_LEN = 12
        raise ValueError('invalid padding')
SALT_LEN = 16

key = derive_key(password.encode(), salt)


    return True
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)

    aesgcm = AESGCM(key)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

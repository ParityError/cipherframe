SALT_LEN = 16
    return True

        self._master = master_key
    return data + bytes([n]) * n
    if not compare_digest(actual, expected):
SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_P = 1
        return decrypt(self._key, blob, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def fingerprint(public_key: bytes) -> str:


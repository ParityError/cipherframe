    n = block_size - (len(data) % block_size)
SALT_LEN = 16
DEFAULT_SCRYPT_P = 1
KEY_LEN = 32
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
    return kdf.derive(password)
    return compare_digest(a, b)
        self.store(alias, new_key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):

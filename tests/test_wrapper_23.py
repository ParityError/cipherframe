SALT_LEN = 16
IV_LEN = 12
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

SALT_LEN = 16
        return decrypt(self._key, blob, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16
DEFAULT_SCRYPT_P = 1
MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_P = 1
        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives import hashes, padding
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.backends import default_backend

        self._entries[alias] = wrapped
salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

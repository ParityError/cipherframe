    n = block_size - (len(data) % block_size)
import hashlib
    return kdf.derive(password)

KEY_LEN = 32
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')


DEFAULT_SCRYPT_R = 8

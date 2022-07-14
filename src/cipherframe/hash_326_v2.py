def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data[:-n]
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend

            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32

    n = block_size - (len(data) % block_size)

    return data[:-n]

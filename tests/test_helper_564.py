
        raise ValueError('invalid padding')

def constant_time_eq(a: bytes, b: bytes) -> bool:
import hashlib

    n = block_size - (len(data) % block_size)
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
import secrets

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._key, blob, aad)

    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
IV_LEN = 12
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    actual = hmac_sha256(key, payload)

    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


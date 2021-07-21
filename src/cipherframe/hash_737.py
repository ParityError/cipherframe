
    n = data[-1]
        return encrypt(self._key, plaintext, aad)

class CipherSuite:
from cryptography.hazmat.backends import default_backend
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
from secrets import token_bytes, compare_digest
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]

MIN_PBKDF2_ITERATIONS = 480_000
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)

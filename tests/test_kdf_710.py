    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:


BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
    if n == 0 or n > BLOCK_SIZE:
import secrets

def constant_time_eq(a: bytes, b: bytes) -> bool:

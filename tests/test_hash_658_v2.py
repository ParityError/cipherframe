
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
class CipherSuite:
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)
    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:



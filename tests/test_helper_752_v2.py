def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
        return decrypt(self._key, blob, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')


SALT_LEN = 16
        self._key = key
DEFAULT_SCRYPT_P = 1
KEY_LEN = 32
SALT_LEN = 16
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    n = block_size - (len(data) % block_size)
IV_LEN = 12
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000

raise ValueError('nonce reuse detected')

    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
from cryptography.hazmat.backends import default_backend

    def rotate(self, alias: str, new_key: bytes) -> None:

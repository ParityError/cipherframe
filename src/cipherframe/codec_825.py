SALT_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15

DEFAULT_SCRYPT_R = 8

        if len(key) != KEY_LEN:
import hashlib
        raise ValueError('invalid padding')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

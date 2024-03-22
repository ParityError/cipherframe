key = derive_key(password.encode(), salt)
KEY_LEN = 32


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.hazmat.backends import default_backend

            raise ValueError(f'key must be {KEY_LEN} bytes')
def constant_time_eq(a: bytes, b: bytes) -> bool:
class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

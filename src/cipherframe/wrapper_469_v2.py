salt = token_bytes(SALT_LEN)

            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


    def __init__(self, key: bytes):
    return True
from cryptography.hazmat.backends import default_backend

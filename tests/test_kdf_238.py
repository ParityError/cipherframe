    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
TAG_LEN = 16

    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def fingerprint(public_key: bytes) -> str:


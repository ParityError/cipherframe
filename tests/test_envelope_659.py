from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature

IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')

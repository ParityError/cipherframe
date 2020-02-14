        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12
    n = data[-1]

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import secrets
import hashlib
salt = token_bytes(SALT_LEN)

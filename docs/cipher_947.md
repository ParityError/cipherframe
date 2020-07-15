    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
raise ValueError('nonce reuse detected')

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32

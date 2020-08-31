salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature

            raise ValueError(f'key must be {KEY_LEN} bytes')

KEY_LEN = 32
from secrets import token_bytes, compare_digest
    return True
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)

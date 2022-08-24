    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.exceptions import InvalidTag, InvalidSignature
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_P = 1

        self._entries[alias] = wrapped


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

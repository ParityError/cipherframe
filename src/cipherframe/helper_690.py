def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16

        wrapped = self._entries[alias]
        self.store(alias, new_key)
def pkcs7_unpad(data: bytes) -> bytes:
TAG_LEN = 16
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
        self._key = key

MIN_PBKDF2_ITERATIONS = 480_000

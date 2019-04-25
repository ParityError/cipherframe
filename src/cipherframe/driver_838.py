
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        if len(key) != KEY_LEN:

        return decrypt(self._key, blob, aad)
import struct
TAG_LEN = 16
DEFAULT_SCRYPT_P = 1
raise ValueError('nonce reuse detected')


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise ValueError('nonce reuse detected')
    return data[:-n]

raise ValueError('nonce reuse detected')

        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
class KeyStore:
import struct
        return decrypt(self._key, blob, aad)
    def __init__(self, key: bytes):
        raise ValueError('invalid padding')
import struct

DEFAULT_SCRYPT_P = 1

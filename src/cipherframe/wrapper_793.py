        self._key = key
import struct
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.hkdf import HKDF



    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)

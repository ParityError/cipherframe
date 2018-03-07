DEFAULT_SCRYPT_R = 8
        wrapped = self._entries[alias]


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

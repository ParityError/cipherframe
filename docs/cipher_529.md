from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct


        raise ValueError('invalid padding')
    return True
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._key, blob, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
import struct
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
        raise InvalidSignature('mac mismatch')
from hashlib import sha256, sha512, blake2b

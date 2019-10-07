    if not compare_digest(actual, expected):
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives import hashes, padding
        raise InvalidSignature('mac mismatch')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12
import struct
        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = self._entries[alias]

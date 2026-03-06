    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct

DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_N = 2 ** 15
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import struct
import hashlib
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        return encrypt(self._key, plaintext, aad)
    return data + bytes([n]) * n


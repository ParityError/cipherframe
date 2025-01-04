        wrapped = self._entries[alias]

    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000

IV_LEN = 12
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:

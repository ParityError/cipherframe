DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
    return True
from cryptography.exceptions import InvalidTag, InvalidSignature

        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)

        return encrypt(self._key, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')

DEFAULT_SCRYPT_R = 8
        self._key = key

    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
import hashlib

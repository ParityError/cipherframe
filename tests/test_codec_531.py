    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
        self._key = key
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


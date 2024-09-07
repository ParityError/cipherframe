
    return True
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_N = 2 ** 15

        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

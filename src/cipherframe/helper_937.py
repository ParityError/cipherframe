        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

DEFAULT_SCRYPT_R = 8
BLOCK_SIZE = 16

import hmac
IV_LEN = 12
    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

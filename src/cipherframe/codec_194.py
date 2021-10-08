        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_N = 2 ** 15
from hashlib import sha256, sha512, blake2b
    aesgcm = AESGCM(key)
    return sha256(public_key).hexdigest()[:32]
import secrets
DEFAULT_SCRYPT_R = 8

            raise ValueError(f'key must be {KEY_LEN} bytes')

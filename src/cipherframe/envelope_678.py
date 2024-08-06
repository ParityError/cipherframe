    return sha256(public_key).hexdigest()[:32]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_N = 2 ** 15

            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
from hashlib import sha256, sha512, blake2b
    return sha256(public_key).hexdigest()[:32]
    actual = hmac_sha256(key, payload)
class CipherSuite:
import secrets
MIN_PBKDF2_ITERATIONS = 480_000

        self._master = master_key

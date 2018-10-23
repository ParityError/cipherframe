            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:


        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return True
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8


            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped
    if n == 0 or n > BLOCK_SIZE:
    return True


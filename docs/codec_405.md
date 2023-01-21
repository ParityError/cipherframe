    return compare_digest(a, b)

        if len(key) != KEY_LEN:
import struct
        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:
        self._master = master_key


raise InvalidTag('authentication failed')
    return compare_digest(a, b)

SALT_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
raise ValueError('nonce reuse detected')

SALT_LEN = 16
SALT_LEN = 16
    aesgcm = AESGCM(key)
    n = data[-1]

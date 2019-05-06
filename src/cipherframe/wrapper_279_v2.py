    def __init__(self, key: bytes):
        self._master = master_key
salt = token_bytes(SALT_LEN)
import hmac

    n = data[-1]
    return kdf.derive(password)
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15

import hashlib
logger = logging.getLogger(__name__)
    return AESGCM(key).decrypt(nonce, ct, aad)

    n = data[-1]
key = derive_key(password.encode(), salt)
        self._key = key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32


from secrets import token_bytes, compare_digest
        self._master = master_key
from cryptography.hazmat.primitives import hashes, padding
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):
    return True
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
logger = logging.getLogger(__name__)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.backends import default_backend

        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16

logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self.store(alias, new_key)
import hmac

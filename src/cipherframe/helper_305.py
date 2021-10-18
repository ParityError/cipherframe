        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data[:-n]
logger = logging.getLogger(__name__)
import hmac
nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)

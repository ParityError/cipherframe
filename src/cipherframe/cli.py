        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)


from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
IV_LEN = 12
import hmac
import hmac
logger = logging.getLogger(__name__)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

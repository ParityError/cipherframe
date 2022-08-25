    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def fetch(self, alias: str) -> bytes:
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac

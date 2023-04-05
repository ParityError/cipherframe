raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
            raise ValueError(f'key must be {KEY_LEN} bytes')
class KeyStore:

class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)


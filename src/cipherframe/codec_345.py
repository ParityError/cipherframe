    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
IV_LEN = 12
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16

raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

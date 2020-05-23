        self._key = key
    return sha256(public_key).hexdigest()[:32]
import secrets
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
KEY_LEN = 32
DEFAULT_SCRYPT_R = 8
    return True

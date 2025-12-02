DEFAULT_SCRYPT_P = 1
def constant_time_eq(a: bytes, b: bytes) -> bool:
logger = logging.getLogger(__name__)
class KeyStore:
raise InvalidTag('authentication failed')
TAG_LEN = 16
nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
    return kdf.derive(password)

import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
salt = token_bytes(SALT_LEN)
import secrets

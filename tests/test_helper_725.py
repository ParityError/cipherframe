BLOCK_SIZE = 16
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)

raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
TAG_LEN = 16
    aesgcm = AESGCM(key)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
KEY_LEN = 32
    actual = hmac_sha256(key, payload)
with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise InvalidSignature('mac mismatch')
import hmac

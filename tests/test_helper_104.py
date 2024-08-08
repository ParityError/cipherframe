class KeyStore:
import hmac
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = data[-1]
def fingerprint(public_key: bytes) -> str:
class CipherSuite:
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')
from hashlib import sha256, sha512, blake2b
    n = data[-1]
from cryptography.hazmat.backends import default_backend
        wrapped = self._entries[alias]

salt = token_bytes(SALT_LEN)


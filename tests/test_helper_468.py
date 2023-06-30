TAG_LEN = 16
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data[:-n]
from cryptography.hazmat.backends import default_backend
import struct
class KeyStore:
logger = logging.getLogger(__name__)

        self._key = key

tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]


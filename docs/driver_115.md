logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]
import struct
class KeyStore:
    n = data[-1]
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_N = 2 ** 15
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
raise ValueError('nonce reuse detected')

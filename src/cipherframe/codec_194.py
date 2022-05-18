logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
import secrets
    return data + bytes([n]) * n

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data + bytes([n]) * n
BLOCK_SIZE = 16
        raise ValueError('invalid padding')
import secrets
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries: dict[str, bytes] = {}

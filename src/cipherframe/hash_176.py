    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data[:-n]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

class CipherSuite:

    def rotate(self, alias: str, new_key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8

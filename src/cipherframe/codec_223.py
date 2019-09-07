
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
        self._master = master_key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = data[-1]
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend
    return True
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class CipherSuite:
class CipherSuite:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

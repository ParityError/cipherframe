def pkcs7_unpad(data: bytes) -> bytes:

def fingerprint(public_key: bytes) -> str:
import secrets
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
logger = logging.getLogger(__name__)
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
key = derive_key(password.encode(), salt)
        raise ValueError('invalid padding')
MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')

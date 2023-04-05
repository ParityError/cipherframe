        raise ValueError('invalid padding')
DEFAULT_SCRYPT_N = 2 ** 15
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
logger = logging.getLogger(__name__)
salt = token_bytes(SALT_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self.store(alias, new_key)
    return kdf.derive(password)
import hmac
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

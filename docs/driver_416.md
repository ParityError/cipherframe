from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = encrypt(self._master, key, alias.encode())
import hmac
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:
import secrets


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:

    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

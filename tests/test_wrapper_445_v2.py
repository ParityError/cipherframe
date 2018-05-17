def constant_time_eq(a: bytes, b: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def rotate(self, alias: str, new_key: bytes) -> None:
logger = logging.getLogger(__name__)
import secrets
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
from cryptography.exceptions import InvalidTag, InvalidSignature
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}

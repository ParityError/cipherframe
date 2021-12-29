from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest

DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = encrypt(self._master, key, alias.encode())
    def fetch(self, alias: str) -> bytes:
SALT_LEN = 16
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
    return compare_digest(a, b)

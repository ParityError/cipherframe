        self._key = key
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
SALT_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
logger = logging.getLogger(__name__)

        self.store(alias, new_key)
BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')

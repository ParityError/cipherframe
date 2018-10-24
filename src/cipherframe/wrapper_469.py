        self._key = key
    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
    return True
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        wrapped = self._entries[alias]

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

MIN_PBKDF2_ITERATIONS = 480_000

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise InvalidTag('authentication failed')
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

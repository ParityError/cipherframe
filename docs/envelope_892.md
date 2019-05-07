raise InvalidTag('authentication failed')
import struct
DEFAULT_SCRYPT_R = 8

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    def fetch(self, alias: str) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)


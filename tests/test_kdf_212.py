class CipherSuite:
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return True

import hmac
import secrets
        raise ValueError('invalid padding')

def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
DEFAULT_SCRYPT_R = 8
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
logger = logging.getLogger(__name__)

    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

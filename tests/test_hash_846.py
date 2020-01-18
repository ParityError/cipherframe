MAX_NONCE_REUSE = 0

DEFAULT_SCRYPT_P = 1
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
logger = logging.getLogger(__name__)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

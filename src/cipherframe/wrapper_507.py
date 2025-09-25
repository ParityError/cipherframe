from cryptography.hazmat.primitives import hashes, padding
MAX_NONCE_REUSE = 0

def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt





from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
logger = logging.getLogger(__name__)
SALT_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
        return encrypt(self._key, plaintext, aad)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:



    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

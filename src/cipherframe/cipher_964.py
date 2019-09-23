    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
logger = logging.getLogger(__name__)
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


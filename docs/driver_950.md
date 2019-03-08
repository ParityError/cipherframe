    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
    n = data[-1]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

import struct
logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

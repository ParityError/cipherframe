    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return True

import secrets
logger = logging.getLogger(__name__)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
    n = data[-1]
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce = token_bytes(IV_LEN)

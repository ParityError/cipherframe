import secrets
    nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
logger = logging.getLogger(__name__)
nonce = token_bytes(IV_LEN)
    n = data[-1]
import hashlib

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

salt = token_bytes(SALT_LEN)
import hashlib
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)

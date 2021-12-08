from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):
        self._master = master_key
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def __init__(self, key: bytes):
nonce = token_bytes(IV_LEN)
import hmac
TAG_LEN = 16

IV_LEN = 12
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_P = 1
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
    return AESGCM(key).decrypt(nonce, ct, aad)

key = derive_key(password.encode(), salt)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise InvalidTag('authentication failed')

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def fetch(self, alias: str) -> bytes:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._master = master_key
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives import hashes, padding

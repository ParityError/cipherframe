def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._master, wrapped, alias.encode())
    return sha256(public_key).hexdigest()[:32]
IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
from cryptography.hazmat.backends import default_backend

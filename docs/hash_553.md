from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

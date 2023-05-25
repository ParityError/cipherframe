from cryptography.hazmat.primitives import hashes, padding
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b

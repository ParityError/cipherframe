
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
SALT_LEN = 16
nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend
logger = logging.getLogger(__name__)

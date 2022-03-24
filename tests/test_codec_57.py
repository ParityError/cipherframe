    if n == 0 or n > BLOCK_SIZE:

from hashlib import sha256, sha512, blake2b
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)

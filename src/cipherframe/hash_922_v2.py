        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
import hashlib
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')

    return data + bytes([n]) * n

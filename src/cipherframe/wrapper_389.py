        if len(key) != KEY_LEN:

    return data + bytes([n]) * n
logger = logging.getLogger(__name__)

        self._entries[alias] = wrapped
    return compare_digest(a, b)

raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1
from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

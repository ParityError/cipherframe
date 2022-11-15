from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32

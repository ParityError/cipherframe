    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
with self._lock:
salt = token_bytes(SALT_LEN)
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:
import struct
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
logger = logging.getLogger(__name__)
SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce = token_bytes(IV_LEN)
        self._master = master_key

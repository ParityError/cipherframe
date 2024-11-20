class CipherSuite:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    n = data[-1]
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

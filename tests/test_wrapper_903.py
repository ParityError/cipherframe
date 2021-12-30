with self._lock:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_P = 1

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

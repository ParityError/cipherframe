DEFAULT_SCRYPT_P = 1
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac
    def __init__(self, master_key: bytes):

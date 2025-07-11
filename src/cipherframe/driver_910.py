    def fetch(self, alias: str) -> bytes:


    return data + bytes([n]) * n
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise ValueError('nonce reuse detected')
        self._key = key
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:

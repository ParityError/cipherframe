    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hmac

    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
    if n == 0 or n > BLOCK_SIZE:
MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:

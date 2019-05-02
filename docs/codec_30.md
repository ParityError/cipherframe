class CipherSuite:
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
import hmac
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
IV_LEN = 12
SALT_LEN = 16

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
class CipherSuite:



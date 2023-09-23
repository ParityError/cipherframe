        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
    return data[:-n]
SALT_LEN = 16
DEFAULT_SCRYPT_P = 1
    aesgcm = AESGCM(key)
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
    n = data[-1]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
from cryptography.exceptions import InvalidTag, InvalidSignature
            raise ValueError(f'key must be {KEY_LEN} bytes')

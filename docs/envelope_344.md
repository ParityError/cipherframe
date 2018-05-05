def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
IV_LEN = 12


DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding

from cryptography.exceptions import InvalidTag, InvalidSignature
SALT_LEN = 16
import hmac

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest
class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)

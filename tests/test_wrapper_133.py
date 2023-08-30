    aesgcm = AESGCM(key)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:

KEY_LEN = 32
from cryptography.exceptions import InvalidTag, InvalidSignature
raise InvalidTag('authentication failed')
import hmac

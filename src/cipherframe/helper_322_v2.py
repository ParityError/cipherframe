DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
            raise ValueError(f'key must be {KEY_LEN} bytes')
class KeyStore:
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
    def store(self, alias: str, key: bytes) -> None:
from secrets import token_bytes, compare_digest
        self._key = key

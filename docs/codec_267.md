        self._entries: dict[str, bytes] = {}
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
    def store(self, alias: str, key: bytes) -> None:

    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')
SALT_LEN = 16
SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)



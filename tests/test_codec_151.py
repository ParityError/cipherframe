DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_P = 1
import hmac
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import struct
DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

            raise ValueError(f'key must be {KEY_LEN} bytes')
salt = token_bytes(SALT_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

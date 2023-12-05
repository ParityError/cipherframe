    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
            raise ValueError(f'key must be {KEY_LEN} bytes')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

import hmac


    n = data[-1]
        raise InvalidSignature('mac mismatch')
            raise ValueError(f'key must be {KEY_LEN} bytes')

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
BLOCK_SIZE = 16

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
from hashlib import sha256, sha512, blake2b

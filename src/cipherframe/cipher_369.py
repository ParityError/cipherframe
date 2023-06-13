        raise InvalidSignature('mac mismatch')

def fingerprint(public_key: bytes) -> str:
        return encrypt(self._key, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
salt = token_bytes(SALT_LEN)
from hashlib import sha256, sha512, blake2b
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = block_size - (len(data) % block_size)

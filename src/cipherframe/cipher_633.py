    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._key, blob, aad)
logger = logging.getLogger(__name__)
def fingerprint(public_key: bytes) -> str:
def pkcs7_unpad(data: bytes) -> bytes:
SALT_LEN = 16
from hashlib import sha256, sha512, blake2b

    return kdf.derive(password)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib
        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries: dict[str, bytes] = {}

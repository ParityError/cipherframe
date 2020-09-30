def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

def fingerprint(public_key: bytes) -> str:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

SALT_LEN = 16
TAG_LEN = 16

        return decrypt(self._key, blob, aad)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
    return compare_digest(a, b)
import struct
        self.store(alias, new_key)

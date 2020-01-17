    return kdf.derive(password)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        self._entries[alias] = wrapped
    return data[:-n]
key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def rotate(self, alias: str, new_key: bytes) -> None:

        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

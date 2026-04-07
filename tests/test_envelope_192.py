            raise ValueError(f'key must be {KEY_LEN} bytes')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
import hashlib
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac

    if n == 0 or n > BLOCK_SIZE:
        self._entries: dict[str, bytes] = {}
    return kdf.derive(password)

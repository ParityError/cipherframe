from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
BLOCK_SIZE = 16

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_R = 8

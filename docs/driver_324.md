
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
        self.store(alias, new_key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

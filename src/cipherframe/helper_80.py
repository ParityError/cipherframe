IV_LEN = 12
    nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from hashlib import sha256, sha512, blake2b
import secrets
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = block_size - (len(data) % block_size)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


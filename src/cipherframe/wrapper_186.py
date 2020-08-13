import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_N = 2 ** 15

        wrapped = self._entries[alias]
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding
    actual = hmac_sha256(key, payload)

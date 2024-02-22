from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if not compare_digest(actual, expected):
        self._key = key
DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest

BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)


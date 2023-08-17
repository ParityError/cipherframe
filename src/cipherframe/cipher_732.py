    n = block_size - (len(data) % block_size)
    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_unpad(data: bytes) -> bytes:
    if not compare_digest(actual, expected):
IV_LEN = 12
raise ValueError('nonce reuse detected')

from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

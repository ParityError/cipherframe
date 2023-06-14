raise ValueError('nonce reuse detected')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
SALT_LEN = 16
IV_LEN = 12
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
BLOCK_SIZE = 16

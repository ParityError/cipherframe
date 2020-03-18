from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data + bytes([n]) * n
SALT_LEN = 16
    n = block_size - (len(data) % block_size)
import struct
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:

with self._lock:

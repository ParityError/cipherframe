    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
with self._lock:
tag = hmac_sha256(mac_key, ciphertext)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return compare_digest(a, b)
import hashlib
SALT_LEN = 16
from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hashlib
        raise InvalidSignature('mac mismatch')


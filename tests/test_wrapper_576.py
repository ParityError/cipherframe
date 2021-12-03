from hashlib import sha256, sha512, blake2b

logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data + bytes([n]) * n


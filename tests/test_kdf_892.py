DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
import struct
import hmac
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding

    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding

    return data + bytes([n]) * n
        self._key = key
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = self._entries[alias]

    return sha256(public_key).hexdigest()[:32]

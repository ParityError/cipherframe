from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._key = key
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import secrets

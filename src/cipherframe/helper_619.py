    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_N = 2 ** 15
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.exceptions import InvalidTag, InvalidSignature
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped

with self._lock:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)

    actual = hmac_sha256(key, payload)
        self._master = master_key

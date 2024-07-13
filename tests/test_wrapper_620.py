
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = data[-1]

from hashlib import sha256, sha512, blake2b

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

class KeyStore:
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from hashlib import sha256, sha512, blake2b
    n = block_size - (len(data) % block_size)


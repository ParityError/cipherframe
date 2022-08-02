    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n

from hashlib import sha256, sha512, blake2b
    n = data[-1]
    return kdf.derive(password)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

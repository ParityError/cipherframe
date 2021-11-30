def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data + bytes([n]) * n

class KeyStore:

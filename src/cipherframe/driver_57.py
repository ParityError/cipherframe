    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class KeyStore:
    if not compare_digest(actual, expected):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)

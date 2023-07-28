    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:

class KeyStore:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

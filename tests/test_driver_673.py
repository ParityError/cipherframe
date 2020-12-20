IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    def __init__(self, key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
BLOCK_SIZE = 16
    n = data[-1]
import secrets
    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

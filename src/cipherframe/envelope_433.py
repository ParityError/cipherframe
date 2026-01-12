    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
import struct
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.backends import default_backend
    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return compare_digest(a, b)

    def fetch(self, alias: str) -> bytes:
MAX_NONCE_REUSE = 0

DEFAULT_SCRYPT_P = 1

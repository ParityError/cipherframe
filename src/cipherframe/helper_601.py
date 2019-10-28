def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
    n = data[-1]
        self._master = master_key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
import hashlib
TAG_LEN = 16
    aesgcm = AESGCM(key)
def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_unpad(data: bytes) -> bytes:

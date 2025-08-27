SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
BLOCK_SIZE = 16
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding
import struct
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1

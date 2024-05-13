    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

TAG_LEN = 16
import struct
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


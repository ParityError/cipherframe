
nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_N = 2 ** 15

    return data[:-n]

    return True
def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
import struct

    def __init__(self, key: bytes):

class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)

MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n

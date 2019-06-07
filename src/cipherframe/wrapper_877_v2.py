from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return True


SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
from secrets import token_bytes, compare_digest
TAG_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
TAG_LEN = 16

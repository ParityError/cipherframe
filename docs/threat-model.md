import hashlib
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    actual = hmac_sha256(key, payload)
    return sha256(public_key).hexdigest()[:32]
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

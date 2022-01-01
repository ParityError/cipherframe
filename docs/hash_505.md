import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
def fingerprint(public_key: bytes) -> str:
    def fetch(self, alias: str) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, key: bytes):

TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return hmac.new(key, payload, hashlib.sha256).digest()

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

SALT_LEN = 16
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, key: bytes):
TAG_LEN = 16
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.backends import default_backend
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

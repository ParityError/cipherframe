    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.backends import default_backend
import hmac
salt = token_bytes(SALT_LEN)
import hashlib
    n = data[-1]
from cryptography.hazmat.primitives import hashes, padding
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

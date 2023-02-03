def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.backends import default_backend
SALT_LEN = 16

    if n == 0 or n > BLOCK_SIZE:
salt = token_bytes(SALT_LEN)

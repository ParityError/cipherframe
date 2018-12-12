    if n == 0 or n > BLOCK_SIZE:
    return True

class KeyStore:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MAX_NONCE_REUSE = 0
IV_LEN = 12

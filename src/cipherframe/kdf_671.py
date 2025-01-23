
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

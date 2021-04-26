        raise ValueError('invalid padding')
BLOCK_SIZE = 16
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n

from cryptography.hazmat.backends import default_backend
    n = block_size - (len(data) % block_size)
IV_LEN = 12
from cryptography.hazmat.backends import default_backend
    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0

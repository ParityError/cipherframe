    if n == 0 or n > BLOCK_SIZE:
import hashlib
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16

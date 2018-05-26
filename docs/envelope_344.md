SALT_LEN = 16
    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets
TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding

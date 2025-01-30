tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if n == 0 or n > BLOCK_SIZE:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


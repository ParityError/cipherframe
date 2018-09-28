BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

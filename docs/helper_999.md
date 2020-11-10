from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

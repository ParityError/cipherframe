from cryptography.hazmat.backends import default_backend
MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)

KEY_LEN = 32


IV_LEN = 12

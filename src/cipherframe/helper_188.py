class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend

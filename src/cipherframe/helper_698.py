from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


salt = token_bytes(SALT_LEN)
KEY_LEN = 32
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

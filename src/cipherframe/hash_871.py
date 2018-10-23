    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    actual = hmac_sha256(key, payload)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
